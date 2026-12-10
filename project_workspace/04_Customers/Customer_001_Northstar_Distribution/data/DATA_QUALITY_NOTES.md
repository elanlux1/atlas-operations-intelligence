# Data quality notes (fictional dataset)

These imperfections were introduced **on purpose** to mirror a real ticketing extract. None has been corrected.
This file says *what kind* of issue exists and where to look. It does not say how many records are affected.
Finding and sizing each issue is part of the exercise.

For every issue, record: how you detected it, how many records it affects, how you treated it (exclude, keep, flag,
sensitivity test), and how it changes your metrics.

## 1. Reopening reasons

- `reopen_reason` is sometimes blank, or holds placeholders such as `Unknown`, `unknown`, `N/A`, `TBD`, `Other`.
- Some reasons look valid but have `reason_confidence` = `Low` and an empty or one-character comment.
- Real reasons use inconsistent spellings for the same cause (for example `Carrier info changed after closure`,
  `Carrier Info Changed`, `carrier_info_changed`). You need to build a mapping to a standard taxonomy.
- `reopen_trigger` is occasionally blank.

## 2. Investigation notes

- `notes` can be blank, or contain filler text (`n/a`, `see prev`, `checked`, `...`, `as above`).
- `performed_by` is blank on a few rows.
- A few `activity_type` values use legacy labels (for example `TMS lookup`, `Called carrier`,
  `Carrier tracking check`, `WMS check`) for the same activity as a standard label.

## 3. Inconsistent category and team naming

- `tickets.ticket_category` mixes canonical names with variants (`CARRIER_DELAY`, `Carrier Delays`, `WH Delay`,
  `missing_tracking_update`, and so on). `exceptions.exception_category` uses canonical names only.
- `tickets.current_team` sometimes uses abbreviations (`CS`, `Ops Exceptions`, `OPS-EXCEPTIONS`, `WH Liaison`, ...).
- `resolution_category` writes "duplicate" in several ways.

## 4. Reassigned tickets and handoffs

- Ownership changes appear in three places that do not always tell the same story:
  `tickets` (initial vs current assignee), `reopen_events` (previous vs new owner) and `ticket_status_history`
  (rows where `previous_status` = `new_status` with a "Reassigned to..." comment).
- `Reassign investigation` rows in investigation_events are logged by the agent handing over.

## 5. Duplicate tickets

- Some tickets were closed as duplicates (resolution category contains "duplicate"). Some of these have a
  `parent_ticket_id`, some do not, and some have no `exception_id`.
- Other likely duplicates were **never** marked: two tickets on the same shipment and episode, created minutes apart,
  by different agents, both worked and resolved. They sit inside the eligible population.

## 6. Delayed and corrected status updates

- On some tickets, the `Resolved` row in ticket_status_history is logged hours or days after
  `tickets.initial_resolution_at`, with a comment about a bulk sync. The two sources disagree about when the ticket was
  resolved, and the disagreement can move a ticket across the follow-up cutoff depending on which you trust.
- Some tickets go `Resolved -> In Progress -> Resolved` within minutes with a "resolved by mistake" comment. These are
  corrections, not reopenings, and have no row in reopen_events.
- Auto-close (`Resolved -> Closed` by `SYSTEM`) happens 5 days after resolution. A ticket can be reopened from `Closed`.

## 7. Missing timestamps

- Some tickets have a blank `initial_resolution_at` even though their status history shows a `Resolved` transition and
  the ticket is `Closed`. Under the reference definition they are excluded from the denominator.
- `exceptions.exception_resolved_at` is blank for open exceptions and stores the latest resolution only.

## 8. Missing or broken links between tickets and exception episodes

- Some tickets have no `exception_id`. The initial relationship validation found **45 blank references** among 1,169
  tickets. These tickets have a shipment ID, but the exception episode cannot be identified through
  `tickets.exception_id` alone.
- Some follow-up tickets are linked by `parent_ticket_id` only, others by `exception_id` only, others by a
  `Continuation` exception only, and some by **nothing**. For unlinked tickets you can only infer the relationship from
  the shipment, timing, category and notes.
- Some exceptions have a blank `episode_relationship` and/or `related_exception_id`, including some exceptions raised
  around the time of a follow-up ticket that no ticket points to.
- A `New episode` exception can share a category with the earlier one. Same category does not mean same problem.

## 9. Deliberate orphaned references

- The initial relationship validation found **3 populated `tickets.exception_id` values** that do not exist in
  `exceptions.csv`. The affected tickets are NSD-TCK-104853, NSD-TCK-105007 and NSD-TCK-105025.
- The broken IDs are EXC-3399915, EXC-3399901 and EXC-3399908 respectively. A search across all six files found these
  IDs only in the corresponding ticket rows and investigation-event rows for those same tickets. They do not appear
  in `exceptions.csv`, `ticket_status_history.csv`, `reopen_events.csv` or `shipments.csv`.
- Each affected shipment has exactly one exception record. Each candidate record matches the ticket category, was
  created before the ticket, and has an `exception_resolved_at` exactly equal to the ticket's
  `initial_resolution_at`. These are **strong circumstantial candidate matches**, not confirmed relationships.
- For the three broken-reference tickets, the candidate exception belongs to the same shipment. Do not replace the
  broken IDs or count these as valid links without confirmation from the source system or data owner.
- All 1,121 populated references that do exist in `exceptions.csv` passed the shipment ID comparison: **zero
  shipment ID mismatches** were found among valid references.
- One investigation event has a `ticket_id` that does not exist (a mistyped ID).
- A couple of investigation events carry a `shipment_id` that differs from their ticket's shipment.

## 10. Snapshot inconsistencies

- `shipments.exception_count` comes from a TMS snapshot and does not always match the number of rows in exceptions.csv.
- Shipment-level fields are a snapshot at extraction. They do not show the status at the time of the investigation.

## 11. Structural limitations

- **Unequal follow-up.** Eligible tickets have between 14 and roughly 90 days of follow-up. Early tickets have more
  time to be reopened than late ones. Consider a fixed-window measure (for example "reopened within 14 days").
- **Right-censoring.** Tickets reopened near extraction may still be in progress, so their rework time is incomplete.
- **Pre-window tickets** appear in history and investigation files and can show activity inside the window.
- **Waiting time** is the agent's estimate of elapsed waiting after an activity. It is not measured system time, and it
  can overlap with work on other tickets.
- **Agent effort** only covers logged activities. Unlogged work (chats, unrecorded calls) is invisible.
- There is no data on customer satisfaction, cost per minute or SLA penalties. Any money value in a business case
  would be an **assumption** you have to label as such.

## 12. Investigation note: broken references reviewed

**Validation scope:** `tickets.exception_id` checked against `exceptions.exception_id` by exact ID match. No source
records were modified.

**Counts:**
- Total tickets: 1,169
- Blank exception references: 45
- Populated but broken exception references: 3
- Valid exception references: 1,121
- Shipment ID mismatches among the 1,121 valid references: 0

**Detailed review of the three broken references:**
- NSD-TCK-104853 / EXC-3399915 / shipment SYN-SHP-2623517 / candidate EXC-3301988.
- NSD-TCK-105007 / EXC-3399901 / shipment SYN-SHP-2627828 / candidate EXC-3302198.
- NSD-TCK-105025 / EXC-3399908 / shipment SYN-SHP-2628356 / candidate EXC-3302223.

For each ticket, the candidate is the only exception recorded for that shipment and matches the ticket category and
timing; the exception resolution timestamp also exactly matches the ticket's initial resolution timestamp. These
observations are circumstantial evidence only. The three IDs remain broken references and the candidate links remain
unconfirmed. The investigation-event rows repeat the broken ID already present on each ticket and are not independent
confirmation.

**Additional unresolved conflict for NSD-TCK-105025:** the ticket resolution category is "Returned to sender", while
the shipment snapshot at extraction says "Delivered". Investigation notes include a failed delivery attempt, missing
proof of delivery during the investigation, and a new ETA communicated to the customer. No shipment-level status
history, return scan, redelivery event or final proof of delivery is present in the six files. Do not select either
status as correct without TMS/carrier milestone history or data-owner confirmation.

**Disposition:** retain the original data unchanged. Flag the three broken references; do not automatically replace
them with candidate IDs. Request source-system or data-owner verification. Keep the 45 blank references as a separate
investigation group. Do not combine blank and broken references when reporting their causes.
