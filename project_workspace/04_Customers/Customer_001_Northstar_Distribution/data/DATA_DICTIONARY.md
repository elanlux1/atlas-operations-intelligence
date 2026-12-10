# Data dictionary: Atlas Operations Intelligence (fictional dataset)

> All data is synthetic and fictional. Timestamps are UTC, format `YYYY-MM-DD HH:MM:SS`. A blank cell means "not recorded".

Type notation: `string`, `integer`, `decimal`, `timestamp`, `category` (string with a limited set of values).

---

## 1. shipments.csv

One row per shipment created from 2026-08-10 to 2026-11-29.

| Field | Type | Meaning | Relationships / values |
|---|---|---|---|
| shipment_id | string (PK) | Unique shipment identifier, `SYN-SHP-#######`. | Referenced by exceptions, tickets, reopen_events, investigation_events. |
| customer_reference | string | Customer purchase-order reference, `FICT-PO-######`. | Occasionally blank. |
| shipment_created_at | timestamp | When the shipment was booked in the TMS. | |
| origin | category | Shipping distribution centre. | 8 values, e.g. `Mississauga ON - DC01`. |
| destination | category | Destination city and province/state. | |
| carrier | category | Carrier contracted for the shipment (fictional carriers). | 7 values. |
| shipment_value | decimal | Declared goods value, USD equivalent. | |
| shipment_status | category | Shipment status at extraction. | `Delivered`, `In Transit`, `Exception`, `Returned to Sender`, `Booked`, `Cancelled`. |
| service_level | category | Contracted service. | `Standard`, `Expedited`, `Next Day`, `LTL Economy`. |
| exception_count | integer | Number of exceptions on the shipment, from a TMS snapshot. | Should match the count of rows in exceptions.csv, but see data quality notes. |

## 2. exceptions.csv

One row per exception episode: a distinct problem detected on a shipment. Many exceptions are auto-closed and never get a ticket.

| Field | Type | Meaning | Relationships / values |
|---|---|---|---|
| exception_id | string (PK) | Unique exception episode ID, `EXC-#######`. | Referenced by tickets.exception_id and related_exception_id. |
| shipment_id | string (FK) | Shipment the exception belongs to. | -> shipments.shipment_id |
| exception_category | category | Canonical exception category. | `Carrier Delay`, `Warehouse Delay`, `Missing Tracking Update`, `Delivery Failure`, `Data Discrepancy`. |
| exception_created_at | timestamp | When the exception was raised. | |
| exception_resolved_at | timestamp | When the exception was last resolved. | Blank if open. Reflects the latest resolution, not the first. |
| exception_status | category | Status at extraction. | `Open`, `Resolved`, `Resolved - reopened in TMS`, `Auto-closed`. |
| related_exception_id | string (FK) | Earlier exception this one was linked to. | -> exceptions.exception_id. Often blank. |
| episode_relationship | category | How this exception relates to `related_exception_id`. | `Initial episode` (first problem), `Continuation` (same problem as the related exception), `New episode` (a separate problem, even if on the same shipment or of the same category), blank (not recorded). |
| severity | category | Operational severity. | `Low`, `Medium`, `High`, `Critical`. |
| source_system | category | System that raised the exception. | `TMS`, `WMS`, `Carrier Feed`, `Manual`. |

## 3. tickets.csv

One row per ticket, as a **snapshot at extraction**. History is in ticket_status_history.csv.

| Field | Type | Meaning | Relationships / values |
|---|---|---|---|
| ticket_id | string (PK) | Ticket ID, `NSD-TCK-######`. | Referenced by history, reopen and investigation files and by parent_ticket_id. |
| shipment_id | string (FK) | Shipment investigated. | -> shipments.shipment_id |
| exception_id | string (FK) | Exception episode the ticket investigates. | -> exceptions.exception_id. Blank when the agent did not link one. |
| parent_ticket_id | string (FK) | Earlier ticket explicitly linked by the agent (follow-up or duplicate). | -> tickets.ticket_id. Usually blank. |
| ticket_created_at | timestamp | Ticket creation time. | |
| initial_resolution_at | timestamp | **First** time the ticket was resolved, as stored by the ticketing system. Not updated by later reopen/resolve cycles. | Blank if never resolved, or if not recorded. |
| current_status | category | Status at extraction. | `Open`, `In Progress`, `Pending Carrier`, `Pending Warehouse`, `Reopened`, `Resolved`, `Closed`. |
| ticket_category | category | Category chosen by the agent. | Free-ish text: canonical categories plus spelling variants. |
| priority | category | Ticket priority. | `P1` (highest) to `P4`. |
| initial_assignee_id | string | First owning agent. | `AGT-####`. |
| current_assignee_id | string | Owning agent at extraction. | `AGT-####`. |
| initial_team | category | Team of the first owner. | `Customer Service`, `Operations Exceptions`, `Carrier Relations`, `Warehouse Liaison`. |
| current_team | category | Team of the current owner. | Same values plus abbreviations. |
| resolution_category | category | Latest resolution outcome. | Blank if unresolved. Values containing "duplicate" mean closed as a duplicate. |

## 4. ticket_status_history.csv

One row per status change, plus reassignment log rows. Rows are ordered by `changed_at`.

| Field | Type | Meaning | Relationships / values |
|---|---|---|---|
| status_event_id | string (PK) | Event ID, `SE-#######`. | |
| ticket_id | string (FK) | Ticket. | -> tickets.ticket_id |
| previous_status | category | Status before the change. | Blank on the first (`Open`) row. |
| new_status | category | Status after the change. | `Open`, `In Progress`, `Pending Carrier`, `Pending Warehouse`, `Resolved`, `Reopened`, `Closed`. When `previous_status` = `new_status`, the row logs a reassignment, not a status change. |
| changed_at | timestamp | When the change was recorded in the system. | May lag the real-world event (see data quality notes). |
| changed_by | string | Who made the change. | `AGT-####`, `SYSTEM` (automation, e.g. auto-close after 5 days), `INTEGRATION-CARRIER` (carrier feed), `CUSTOMER-PORTAL` (customer action). |
| team | category | Team of `changed_by`. | Team name, `System` or `Customer Portal`. |
| event_comment | string | Free-text comment. | Often blank. |

## 5. reopen_events.csv

One row per **formal reopening** (a transition to `Reopened`), for all tickets, eligible or not.

| Field | Type | Meaning | Relationships / values |
|---|---|---|---|
| reopen_event_id | string (PK) | `ROE-#####`. | |
| ticket_id | string (FK) | Reopened ticket. | -> tickets.ticket_id |
| shipment_id | string (FK) | Ticket's shipment (denormalised). | -> shipments.shipment_id |
| exception_id | string (FK) | Ticket's exception (denormalised). | Blank if the ticket has none. |
| reopen_sequence | integer | 1 for the first reopening of that ticket, 2 for the second, and so on. | |
| reopened_at | timestamp | When the ticket was reopened. | |
| previous_resolved_at | timestamp | The resolution that this reopening undid. | |
| reopened_by | string | Actor who reopened it. | Agent ID or system actor. |
| previous_owner | string | Owner before reopening. | `AGT-####` |
| new_owner | string | Owner after reopening. | `AGT-####`. May equal previous_owner. |
| reopen_trigger | category | What caused the reopening. | `Customer follow-up`, `Carrier scan after closure`, `Internal QA review`, `Warehouse correction`, `Agent self-reopen`, blank. |
| reopen_reason | category | Agent-recorded reason. | Reason taxonomy with spelling variants, plus `Unknown`, `N/A`, `TBD`, `Other`, blank. |
| reason_confidence | category | Agent's confidence in the reason. | `High`, `Medium`, `Low`, blank. |
| supporting_comment | string | Free text. | Often blank or vague. |

## 6. investigation_events.csv

One row per investigation activity performed on a ticket.

| Field | Type | Meaning | Relationships / values |
|---|---|---|---|
| investigation_event_id | string (PK) | `INV-#######`. | |
| ticket_id | string (FK) | Ticket worked. | -> tickets.ticket_id |
| shipment_id | string (FK) | Shipment worked (entered by the agent). | -> shipments.shipment_id |
| exception_id | string (FK) | Ticket's exception. | Blank if the ticket has none. |
| event_timestamp | timestamp | When the activity was logged. | |
| activity_type | category | Activity performed. | `Check TMS record`, `Review WMS information`, `Check carrier tracking`, `Contact carrier`, `Contact warehouse supervisor`, `Review conflicting information`, `Confirm proof of delivery`, `Update customer`, `Reassign investigation`, plus a few legacy labels. |
| performed_by | string | Agent. | `AGT-####`. Occasionally blank. |
| team | category | Agent's team. | |
| source_system | category | Where the work happened. | `TMS`, `WMS`, `Carrier Portal`, `Phone`, `Email`, `Teams Chat`, `Ticketing`, `Ticketing - Email`. |
| active_investigation_minutes | integer | Hands-on agent time spent on the activity. | |
| waiting_time_minutes | integer | Elapsed time spent waiting on a third party after the activity (carrier, warehouse, POD). Not agent effort. | 0 when no wait. |
| outcome | category | Result. | `Information found`, `No new information`, `Conflicting data`, `Awaiting response`, `No response`, `POD confirmed`, `POD missing`, `Customer updated`, `Reassigned`. |
| notes | string | Agent notes. | Can be blank or minimal. |

---

## Key joins

```sql
-- tickets to their exception episode
tickets t LEFT JOIN exceptions e ON t.exception_id = e.exception_id
-- follow-up chain
tickets child LEFT JOIN tickets parent ON child.parent_ticket_id = parent.ticket_id
-- continuation episodes
exceptions later LEFT JOIN exceptions earlier ON later.related_exception_id = earlier.exception_id
```

Use LEFT joins. Several links are blank on purpose.
