# DR-002: Reopening-rate methodology

| Item | Detail |
|---|---|
| Project | Atlas Operations Intelligence (fictional portfolio simulation) |
| Customer | Northstar Distribution (fictional) |
| Status | Approved |
| Date | 2026-12-11 |
| Depends on | DR-001 (duplicate ticket treatment) |
| Files used | `tickets.csv`, `reopen_events.csv`, `ticket_status_history.csv` |

> All data is synthetic. Nothing in this record is a customer-verified fact.
> This record defines the method only. No result has been calculated.

## 1. What the metric answers

**Out of the tickets that were resolved and had a fair chance to be reopened, what share were reopened at least once?**

## 2. Key timestamps

| Item | Value (UTC) |
|---|---|
| Observation window | 2026-09-01 00:00:00 to 2026-11-29 23:59:59 |
| Extraction timestamp | 2026-11-30 06:00:00 |
| Follow-up cutoff | 2026-11-16 06:00:00 (extraction minus 14 days) |

## 3. Denominator: eligible tickets

**Unit:** ticket.

A ticket is eligible only if **all** of these are true:

| # | Condition | Why |
|---|---|---|
| 1 | `ticket_created_at` is on or after 2026-09-01 00:00 and before 2026-11-30 00:00 | Only tickets that started in the window |
| 2 | `initial_resolution_at` is not blank | A ticket must be resolved before it can be reopened |
| 3 | `initial_resolution_at` is on or before 2026-11-16 06:00 | Every ticket gets at least 14 days in which a reopening could be seen |
| 4 | The ticket is not a confirmed duplicate under DR-001 | The 15 later duplicate tickets are not real investigations. Their original tickets stay in |

**Refinement A: exception references do not affect eligibility.**
Tickets with a **blank** `exception_id` (45) or a **broken** `exception_id` (3) stay eligible, as long as they meet
conditions 1–4. The reopening rate is about whether the *same ticket* came back, which is recorded against the
ticket itself. A valid exception ID is not needed to answer that.

**Known gap (not corrected):** 8 tickets are `Closed` but have a blank `initial_resolution_at`. Condition 2 excludes
them. We do not fill in a date. We report them as a data gap.

## 4. Numerator: reopened tickets

**Unit:** ticket.

An eligible ticket is counted as reopened when it has **at least one valid reopening**.

A **reopening** is a row in `reopen_events.csv` that matches a change **to `Reopened`** in `ticket_status_history.csv`.

These are **not** reopenings and are never counted:
- `Resolved -> In Progress` corrections (for example "resolved by mistake")
- `Pending Carrier` / `Pending Warehouse` -> `In Progress`
- Reassignment rows (where the status does not change)

### Refinement B: reopening timestamp validation

A reopening is **valid** only if it passes all of these checks:

| # | Check | Rule |
|---|---|---|
| V1 | After the initial resolution | `reopened_at` is later than the ticket's `initial_resolution_at` |
| V2 | After the resolution it undid | `reopened_at` is later than the event's `previous_resolved_at` |
| V3 | Not after extraction | `reopened_at` is on or before 2026-11-30 06:00 |
| V4 | Matches the status history | A change to `Reopened` exists in the status history for the same ticket at the same time |
| V5 | Sequence is consistent | `reopen_sequence` runs 1, 2, 3... in time order for each ticket. For sequence 1, `previous_resolved_at` equals the ticket's `initial_resolution_at` |

**Handling failures:** a reopening that fails any check is **flagged, not corrected**. It is listed in a validation
log with the check it failed, and it is **not counted** in the numerator. The number of flagged events, and whether
they change any result, is reported with the results.

## 5. Multiple reopenings

A ticket reopened more than once counts as **one** reopened ticket. The rate measures how many tickets did not stay
fixed, so the numerator and denominator must both count tickets. Counting events would let a few problem tickets
inflate the rate.

## 6. Results to produce

| Scenario | Probable duplicates (4) | Reopenings counted |
|---|---|---|
| **A1** | Included | Any valid reopening up to extraction |
| **B1** | Excluded | Any valid reopening up to extraction |
| **A2** | Included | Only tickets whose **first** valid reopening is within 14 days (14 x 24 hours) of `initial_resolution_at` |
| **B2** | Excluded | Same as A2 |

**Formula for every scenario:**

> Reopening rate = eligible tickets with at least one counted reopening / eligible tickets

The 14-day version (A2, B2) puts every ticket on the same footing. Early tickets had up to about 90 days to be reopened,
while late tickets had only 14.

## 7. Resolution timestamp sensitivity check (separate)

Some `Resolved` events in the status history were logged later than `initial_resolution_at`. As a separate check,
re-test denominator condition 3 using the **earliest `Resolved` time in the status history** in place of
`initial_resolution_at`. Report how many tickets would move across the 14-day cutoff, and in which direction.
This check does not replace the main results.

## 8. Supporting metrics

### Refinement C: frequency is not workload

These describe **how often** tickets were reopened. They do **not** measure how much extra work reopenings created.

| Metric | Unit | What it shows |
|---|---|---|
| Total valid reopening events | reopening event | How often reopenings happened |
| Reopenings per reopened ticket | reopening event per ticket | How many times a reopened ticket came back, on average |
| Tickets reopened 2 or more times | ticket | Which problems were hardest to fix |

**Workload will be analysed separately** using `active_investigation_minutes` from `investigation_events.csv`,
kept apart from `waiting_time_minutes`.

## 9. Documentation required with every result

For each scenario, record: numerator (rule and count), denominator (rule and count), unit of analysis, observation
period, inclusions and exclusions, flagged reopenings, and data limitations.

## 10. Out of scope for this record

- The repeat-investigation rate (to be defined in a separate record).
- Workload calculations.
- How blank or broken exception references affect the repeat-investigation rate.
