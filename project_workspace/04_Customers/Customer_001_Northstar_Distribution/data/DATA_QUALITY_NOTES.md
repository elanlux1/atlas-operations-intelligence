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

- Some tickets have no `exception_id`.
- Some follow-up tickets are linked by `parent_ticket_id` only, others by `exception_id` only, others by a
  `Continuation` exception only, and some by **nothing**. For unlinked tickets you can only infer the relationship from
  the shipment, timing, category and notes.
- Some exceptions have a blank `episode_relationship` and/or `related_exception_id`, including some exceptions raised
  around the time of a follow-up ticket that no ticket points to.
- A `New episode` exception can share a category with the earlier one. Same category does not mean same problem.

## 9. Deliberate orphaned references

- A handful of `tickets.exception_id` values point to exception IDs that do not exist in exceptions.csv.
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
