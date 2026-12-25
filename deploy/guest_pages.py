"""Render only the D-42 guest projections at image build time."""
import csv
import hashlib
import io
import json
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
NORTH = "1013 2331 1021 1671 1029 1052 1031 2047 1087 1368".split()
MERIDIAN = "00040 00073 00090 00531 00568 00590 00700 00730 00735 00958".split()


def sources(root):
    manifest = HERE / "sources.json" if (HERE / "sources.json").exists() else HERE.parent / "backend/sources.json"
    data = {}
    for key, spec in json.loads(manifest.read_text()).items():
        raw = (root / spec["path"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
            raise ValueError(key)
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
        if len(rows) != spec["rows"] or len({next(iter(r.values())) for r in rows}) != len(rows):
            raise ValueError(key)
        data[key] = rows
    return data


def panel(title, **fields):
    body = "".join(f"<dt>{k.replace('_', ' ')}</dt><dd>{escape(v or 'Unknown')}</dd>"
                   for k, v in fields.items())
    return f"<article><h2>{title}</h2><dl>{body}</dl></article>"


def timeline(events):
    body = "".join(f"<li><time>{escape(date)}</time><strong>{escape(label)}</strong>{escape(info)}</li>"
                   for date, label, info in sorted(events, key=lambda event: event[0], reverse=True) if date)
    return f"<article><h2>Recorded history · newest first</h2><ol>{body}</ol></article>"


def north(data, number):
    eid = "EXC-330" + number
    e, = [r for r in data["exceptions"] if r["exception_id"] == eid]
    sid = e["shipment_id"]
    s, = [r for r in data["shipments"] if r["shipment_id"] == sid and r["origin"] == "Calgary AB - DC03"]
    tickets = [r for r in data["tickets"] if r["exception_id"] == eid and r["shipment_id"] == sid]
    events = [(s["shipment_created_at"], "Shipment created", sid),
              (e["exception_created_at"], "Exception created", eid),
              (e["exception_resolved_at"], "Exception resolution recorded", e["exception_status"])]
    body = panel("Exception", Exception_ID=eid, Exception_status=e["exception_status"],
                 Severity=e["severity"], Episode=e["episode_relationship"], Source=e["source_system"])
    if tickets:
        t, = tickets
        tid = t["ticket_id"]
        actions = []
        for r in data["investigation_events"]:
            if (r["ticket_id"], r["exception_id"], r["shipment_id"]) == (tid, eid, sid):
                action = (r["event_timestamp"], r["activity_type"], r["outcome"] or "Unknown")
                actions.append(action)
                events.append((*action[:2], f'{action[2]} · {r["team"]} · {r["source_system"]} · '
                               f'{r["active_investigation_minutes"] or "Unknown"} min active · '
                               f'{r["waiting_time_minutes"] or "Unknown"} min waiting'))
        for r in data["ticket_status_history"]:
            if r["ticket_id"] == tid:
                events.append((r["changed_at"], f'{r["previous_status"] or "Initial status"} → {r["new_status"]}', r["team"]))
        if any(r["ticket_id"] == tid for r in data["reopen_events"]):
            raise ValueError("Review reopened ticket before publication")
        date, action, result = max(actions)
        body += panel("Investigation", Ticket=tid, Parent_ticket=t["parent_ticket_id"] or "None recorded",
                      Ticket_status=t["current_status"], Last_investigation_action=action,
                      Action_time=date, Outcome=result, Team=t["current_team"], Priority=t["priority"],
                      Ticket_created=t["ticket_created_at"], Initial_resolution=t["initial_resolution_at"],
                      Resolution_category=t["resolution_category"], Reopen_events="None recorded")
    else:
        body += panel("Investigation", Ticket="No linked ticket in the source files",
                      Parent_ticket="Unavailable", Last_investigation_action="Unknown")
    body += panel("Shipment", Shipment_ID=sid, Origin=s["origin"], Destination=s["destination"],
                  Service=s["service_level"], Shipment_status=s["shipment_status"])
    return e["exception_category"], eid, body, events


def meridian(data, number):
    cid = "MRD-SYN-" + number
    r, = [row for mode in ("proactive", "reactive") for row in data[mode + "_disruption_stock_shortages"]
          if row["case_id"] == cid and row["store_id"] == "STO-073"]
    body = panel("Investigation", Case=cid, Investigation_status=r["investigation_status"],
                 Recorded_action=r["action_taken"], Action_approved=r["action_approved_at"],
                 Detection=r["reported_detection_method"], Signal_source=r["signal_source"],
                 Ticket_and_parent="The shortage files contain no ticket history.")
    body += panel("Inventory snapshot", SKU=r["sku_id"], Store=r["store_id"], Snapshot=r["inventory_snapshot_at"],
                  System_units=r["system_stock_units"], Physical_count_units=r["physical_count_units"],
                  Alternative_stock_units=r["alternative_stock_units"])
    body += panel("Shipment", Shipment_ID=r["shipment_id"], Original_ETA=r["original_eta"],
                  Revised_ETA=r["revised_eta"], Shipment_received=r["actual_shipment_received_at"],
                  Replacement_received=r["replacement_received_at"], Stock_restored=r["stock_restored_at"])
    milestones = {"disruption_occurred_at": "Disruption occurred", "first_recorded_signal_at": "First signal",
                  "store_reported_at": "Store report", "detected_at": "Detection",
                  "inventory_snapshot_at": "Inventory snapshot", "actual_stockout_at": "Stockout",
                  "actual_shipment_received_at": "Shipment received", "action_approved_at": "Action approved",
                  "replacement_received_at": "Replacement received", "stock_restored_at": "Stock restored"}
    events = [(r[k], label, r["action_taken"] if k == "action_approved_at" else "") for k, label in milestones.items()]
    return r["disruption_type"], cid, body, events


def build(root, output):
    data = sources(root)
    index = (HERE / "guest.html").read_text()
    head = index.split("<header>")[0]
    output.mkdir(exist_ok=True)
    for prefix, company, numbers, render in [("N", "Northstar", NORTH, north), ("M", "Meridian", MERIDIAN, meridian)]:
        for i, number in enumerate(numbers, 1):
            code = f"{prefix}{i:02}"
            title, ref, body, events = render(data, number)
            if f'{code} · {escape(title)}</strong><small>{ref} · ' not in index:
                raise ValueError(code)
            page = head.replace("Guest investigations", f"{code} · {escape(title)}") + f"""
<header><a href="/guest#{code}">← All guest cases</a> &nbsp; / &nbsp; {company} · {code}
<h1>{escape(title)}</h1>Fictional historical records · Read only · Missing values are unknown</header>
<main><section>{body}</section>{timeline(events)}</main></html>"""
            (output / f"{code}.html").write_text(page)


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
