# Atlas Operations Intelligence: synthetic discovery dataset

> **FICTIONAL DATA.** Every record in this package is synthetic and was generated for a training exercise.
> "Northstar Distribution", its agents, carriers, shipments and customers are invented. None of this is production
> data from any real company, and no figure in it is a customer-verified fact. Shipment IDs start with `SYN-` and
> customer references start with `FICT-` so the data cannot be mistaken for real records.

## 1. Scenario

Northstar Distribution is a fictional logistics and distribution business operating across Canada and the United States.
It handles roughly 12,000 shipments a month from eight distribution centres (DC01 to DC08). It uses a TMS (transport
management system), a WMS (warehouse management system) and external carrier tracking portals.

When a shipment hits a problem, an **exception** is raised. These include carrier delays, warehouse delays, missing
tracking updates, delivery failures and data discrepancies. Customer Service, Operations Exceptions, Carrier Relations
and Warehouse Liaison teams investigate exceptions through **tickets**.

Operations leaders believe that many investigations "come back": tickets get reopened, or the same shipment problem is
investigated again on a new ticket. As the AI Product Manager on *Atlas Operations Intelligence*, you are running
discovery to find out whether that belief holds up in the data, how big the problem is, and whether the data is good
enough to support a business case.

## 2. Files

| File | Grain (one row per...) | Approx. rows |
|---|---|---|
| `data/shipments.csv` | shipment | 43,500 |
| `data/exceptions.csv` | exception episode | 1,870 |
| `data/tickets.csv` | ticket (current snapshot) | 1,170 |
| `data/ticket_status_history.csv` | ticket status transition (plus reassignment log rows) | 5,960 |
| `data/reopen_events.csv` | formal reopening event | 160 |
| `data/investigation_events.csv` | investigation activity | 5,400 |

All files are UTF-8 CSV with a header row and comma separators. Blank cells mean "no value recorded". They are never
zero or "N/A" unless the text itself says so. All timestamps are **UTC** in the format `YYYY-MM-DD HH:MM:SS`.

`shipments.csv` covers all shipments created from 2026-08-10, including the ~97% that never had an exception, so you
can see exceptions and tickets in proportion to total volume.

## 3. How the files connect

```
shipments (shipment_id)
  ├── exceptions (exception_id, shipment_id, related_exception_id -> exceptions)
  └── tickets (ticket_id, shipment_id, exception_id -> exceptions, parent_ticket_id -> tickets)
        ├── ticket_status_history (ticket_id)
        ├── reopen_events (ticket_id, shipment_id, exception_id)
        └── investigation_events (ticket_id, shipment_id, exception_id)
```

- `shipment_id` connects everything to the physical shipment.
- `exception_id` identifies an **exception episode**, meaning one distinct problem on a shipment. A shipment can have
  several separate episodes. A later exception is only a continuation of an earlier one when `episode_relationship` says
  so, not just because it is on the same shipment.
- `ticket_id` connects a ticket to its status history, reopen events and investigation activity.
- `parent_ticket_id` marks a ticket an agent explicitly linked to an earlier ticket (for example a follow-up or a duplicate).

A small number of broken references are **deliberate** and documented in `DATA_QUALITY_NOTES.md`. Apart from those,
every reference resolves.

## 4. Observation window and extraction

| Item | Value |
|---|---|
| Observation window | 2026-09-01 00:00:00 to 2026-11-29 23:59:59 UTC (90 days) |
| Extraction timestamp | 2026-11-30 06:00:00 UTC |
| Minimum follow-up period | 14 days after initial resolution |
| Follow-up cutoff | 2026-11-16 06:00:00 UTC (extraction minus 14 days) |

Events up to the extraction timestamp are included. Nothing after it exists in the files.

### 4.1 Reopening-rate denominator (reference definition)

A ticket is **eligible for reopening analysis** when *all* of these are true in `tickets.csv`:

1. `ticket_created_at` is inside the observation window (on or after 2026-09-01 00:00 and before 2026-11-30 00:00).
2. `initial_resolution_at` is not blank, meaning the ticket was initially resolved.
3. `initial_resolution_at` is on or before the follow-up cutoff (2026-11-16 06:00). This gives at least 14 days in which a
   reopening could be observed.
4. `resolution_category` does not contain the word "duplicate" (case-insensitive). Tickets closed as duplicates are
   administrative closures, not investigations.

### 4.2 Excluded populations

| Population | Rule | Why |
|---|---|---|
| Created before the window | `ticket_created_at` < 2026-09-01 | Their lifecycle started outside the window. They appear in the files (some activity happens inside the window) so you can see them, but they are not in the denominator. |
| Too close to extraction | `initial_resolution_at` > 2026-11-16 06:00 | Less than 14 days to observe a reopening. Counting them would understate the rate. |
| Never initially resolved | `initial_resolution_at` blank | Still open, or the resolution timestamp is missing (see data quality notes). |
| Closed as duplicate | `resolution_category` contains "duplicate" | Not a genuine investigation. |

Reopening events on excluded tickets are still in `reopen_events.csv`. **You must filter them out yourself.**

### 4.3 Reference definitions for the other metrics

These are starting definitions. Part of your job is to challenge them and say whether you would change them.

- **Formal reopening:** a row in `reopen_events.csv`, mirrored by a transition *to* `Reopened` in
  `ticket_status_history.csv`. Other status changes (for example `Resolved -> In Progress`, `Pending Carrier -> In Progress`,
  or reassignment rows) are **not** reopenings.
- **Investigated shipment:** a shipment with at least one ticket that is eligible under 4.1.
- **Repeat investigation (reference rule):** an investigated shipment receives a *new* ticket that is created after an
  eligible ticket's `initial_resolution_at` (and before extraction), **and** the new ticket is linked to the same
  investigation by at least one of these:
  - the same `exception_id`;
  - `parent_ticket_id` pointing to the earlier ticket;
  - an `exception_id` whose `episode_relationship` is `Continuation` and whose `related_exception_id` is the earlier
    ticket's exception.

  A new ticket for a genuinely **new episode** on the same shipment does *not* count. Tickets with no links at all
  cannot be classified under this rule. You decide how to treat them and must justify your choice.
- **Documented reopening reason:** `reopen_reason` is a recognisable cause (not blank, `Unknown`, `N/A`, `TBD` or
  `Other`) **and** `reason_confidence` is `High` or `Medium`. Anything else counts as missing, unknown or insufficiently
  documented.

## 5. How the data was produced

The data was generated by a seeded script designed around the illustrative discovery findings in the project brief
(about 1,000 eligible tickets, a roughly 12% reopening rate, a roughly 9% repeat-investigation rate, and about 40% of
reopening reasons undocumented). **These are hypotheses for you to test, not facts.** Use the reference definitions
above to check whether the data supports them, and what changes if you use different, defensible definitions.

Timestamps follow realistic working patterns. Teams, handoffs, carrier and warehouse waiting times, and investigation
notes vary by exception category. The imperfections were added on purpose so you can find them.

## 6. Suggested workflow

1. Read `DATA_DICTIONARY.md`.
2. Load the six files (Python/pandas, SQL, or Excel Power Query, since `shipments.csv` is large for plain Excel formulas).
3. Profile each file before calculating anything: row counts, blanks, distinct values, date ranges.
4. Read `DATA_QUALITY_NOTES.md` and decide how you will treat each issue. Write your decisions down.
5. Work through `ANALYSIS_TASKS.md`.
