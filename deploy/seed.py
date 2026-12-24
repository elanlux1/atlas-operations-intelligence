"""Offline provisioning. Only scoped projections are granted to the service."""
import json

import psycopg

import demo_setup
import importer

north = {k: v for k, v in importer.SOURCES.items() if v["tenant"] == "northstar"}
if len(north) != 6 or len(importer.SOURCES) != 8:
    raise SystemExit("Incomplete source manifest")
config = demo_setup.provision()
with psycopg.connect() as db:
    db.execute("""
        CREATE SCHEMA north;
        REVOKE ALL ON SCHEMA north FROM PUBLIC;
        CREATE ROLE north_summary NOLOGIN;
        GRANT USAGE ON SCHEMA north TO north_summary;
        CREATE TABLE north.summary AS
        SELECT s.kind, s.row_count AS rows, s.imported_at
        FROM evidence.source s
        WHERE s.tenant='northstar' AND s.row_count = (
            SELECT count(*) FROM evidence.record r
            WHERE r.tenant=s.tenant AND r.kind=s.kind
        );
        GRANT SELECT ON north.summary TO north_summary;
    """)
    totals = dict(db.execute("SELECT kind, rows FROM north.summary").fetchall())
    if totals != {key: source["rows"] for key, source in north.items()}:
        raise SystemExit("Incomplete Northstar summary")
    config["north_summary"] = demo_setup.login(db, "north_summary_login", "north_summary")
    db.execute("""
        CREATE ROLE north_coordinator NOLOGIN;
        GRANT USAGE ON SCHEMA north TO north_coordinator;
        CREATE TABLE north.shipment AS
        SELECT source_id AS shipment_id, fields->>'origin' AS origin,
               fields->>'destination' AS destination, fields->>'shipment_status' AS shipment_status,
               fields->>'shipment_created_at' AS shipment_created_at,
               fields->>'service_level' AS service_level
        FROM evidence.record WHERE tenant='northstar' AND kind='shipments'
            AND fields->>'origin'='Calgary AB - DC03' AND fields->>'shipment_id'=source_id;
        ALTER TABLE north.shipment ADD PRIMARY KEY (shipment_id);
        GRANT SELECT ON north.shipment TO north_coordinator;
    """)
    config["north_coordinator"] = demo_setup.login(db, "north_coord_login", "north_coordinator")
    for user, table, other in (("north_coord_login", "north.shipment", "north.summary"),
                               ("north_summary_login", "north.summary", "north.shipment")):
        for relation in (table, other, "private.stock", "atlas_health.summary",
                         "evidence.record", "evidence.source", "atlas_audit.events"):
            allowed = db.execute("SELECT has_table_privilege(%s, %s, 'SELECT')",
                                 (user, relation)).fetchone()[0]
            if allowed != (relation == table):
                raise SystemExit("Unexpected Northstar permissions")
print(json.dumps(config))
