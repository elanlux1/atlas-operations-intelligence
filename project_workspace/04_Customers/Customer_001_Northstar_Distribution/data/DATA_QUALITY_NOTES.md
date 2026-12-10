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

## 13. Investigation note: review of 45 tickets with blank exception references

**Scope:** reviewed all 45 tickets with a blank `tickets.exception_id`. Candidate exceptions were identified using the same shipment, category, timing, whether an exception was already linked to another ticket, parent-ticket links and episode relationship fields. Source values were not changed.

**Grouping and assessment:**

| Group | Tickets | Count | Assessment |
|---|---|---:|---|
| A: clean single match | NSD-TCK-104255, 104500, 104599, 104762, 104797, 104825, 104947, 104952, 104974, 105012, 105053, 105075, 105147, 105188, 105237, 105254, 105255, 105297, 105306, 105314 | 20 | Strong candidate exception on the same shipment, but not a confirmed link. |
| B: parent-linked follow-up | NSD-TCK-104300, 104495, 104547, 104733, 104750, 104793, 104866, 104925, 104975, 105013, 105323, 105344 | 12 | Probable relationship to the parent's exception; the parent link alone does not prove the same episode. |
| C: near-simultaneous ticket | NSD-TCK-104901, 105100, 105152 | 3 | Possible duplicate investigations; reviewed separately in section 14. |
| D: two candidate exceptions | NSD-TCK-104527, 104597, 104903, 104961, 104967 | 5 | A newer unclaimed exception is more plausible, but blank episode relationship data prevents confirmation of new episode versus continuation. |
| E: late ticket without a link | NSD-TCK-104641, 104689, 104917, 105002, 105094 | 5 | Inconclusive: the only exception is older and already linked to an earlier ticket; available records do not establish whether this is the same episode or a new problem. |

All 45 tickets had at least one same-shipment candidate with a matching category. Category therefore did not distinguish candidates. The category mapping was used for comparison only; original values were not normalised or changed.

**Disposition:** none of the 45 blank references can be promoted to a confirmed exception link using the available files alone. Keep candidate links in an analysis-only field or register, preserve the source blanks, and retain the evidence group and confidence level. Do not silently fill `tickets.exception_id`. Groups A, B and D have candidate links with differing confidence; Group C needs duplicate review; Group E remains inconclusive.

## 14. Investigation note: three near-simultaneous ticket pairs in Group C

**Scope:** reviewed the three Group C pairs on the same shipment. In each pair, the later ticket was created while the earlier ticket was still open. The tickets were worked in parallel. This is a focused review of Group C only, not a completed scan of all tickets for duplicate pairs.

| Earlier ticket | Later ticket | Shipment | Creation gap | Evidence and assessment |
|---|---|---|---:|---|
| NSD-TCK-104900 | NSD-TCK-104901 | SYN-SHP-2625111 | 28 minutes | Same category and priority; different agents and teams; no parent link on the later ticket; parallel work for about 15 hours. Conflicting dock details and customer messages appear in the notes. **Probable duplicate**, pending confirmation that both tickets concern the same exception episode. |
| NSD-TCK-105099 | NSD-TCK-105100 | SYN-SHP-2629885 | 11 minutes | Same category and priority; different agents and teams; later ticket has a parent link to the earlier ticket and is explicitly resolved as `Closed - Duplicate`. It nevertheless records three activities and 29 active investigation minutes. **Confirmed duplicate classification in the ticket record.** |
| NSD-TCK-105151 | NSD-TCK-105152 | SYN-SHP-2631913 | 42 minutes | Same category and priority; different agents in the same team; no parent link on the later ticket; parallel work for about two days. Notes refer to different carrier PRO numbers. **Inconclusive** whether these are duplicate investigations of one episode or separate operational issues; verify the PRO numbers and episode identity before classifying as duplicate. |

**Observed effort:** the three later Group C tickets contain 90 logged active-investigation minutes in total (28, 29 and 33 minutes respectively). This is the effort logged on those later tickets only, not a calculation of total duplicated effort across both tickets in each pair.

**Other observations:** no formal reopening event was recorded on the three later Group C tickets. Earlier ticket NSD-TCK-104900 has two reopening events. The pairs were created before the earlier tickets were resolved, so they do not meet the project's strict definition of a new ticket created after a prior investigation was resolved. Keep this intake-overlap pattern distinct from repeat investigation and formal reopening.

**Potential process hypothesis:** multiple intake channels (for example automated alerts, daily reports and customer emails) may create parallel tickets without an effective duplicate check. Treat this as a hypothesis to validate with Northstar, not an established process fact. Conflicting operational findings or customer communications may also create customer-facing risk.

**Disposition:** retain the explicit duplicate classification for NSD-TCK-105100. Treat NSD-TCK-104901 as probable and NSD-TCK-105152 as inconclusive pending episode-level verification. Do not automatically exclude the probable or inconclusive tickets from any future denominator. A broader all-ticket scan, including tickets with valid exception references, is still required before concluding how many duplicate pairs exist in the full extract. No reopening or repeat-investigation rates are calculated in this note.

