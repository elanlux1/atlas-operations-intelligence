# DR-001: How duplicate tickets are treated before calculating metrics

| Item | Detail |
|---|---|
| Project | Atlas Operations Intelligence (fictional portfolio simulation) |
| Customer | Northstar Distribution (fictional) |
| Status | Agreed |
| Date | 2026-12-10 |
| Applies to | Reopening rate and repeat-investigation rate |
| Evidence | `Northstar_duplicate_ticket_candidates.csv` (19-pair register) |

> All data is synthetic. Nothing in this record is a customer-verified fact.

## 1. Why we need this rule

The 19-pair register shows 19 cases where a second ticket was opened for the same shipment problem
while the first ticket was still open. If we count these second tickets as separate investigations,
we inflate both the workload and the rework metrics. We are agreeing on the treatment **before**
calculating anything, so the choice cannot be influenced by the results.

## 2. Key principle

**We exclude or flag only the later (duplicate) ticket in each pair. The earlier ticket is the original
investigation and always stays in the analysis.**

## 3. Rules

| # | Rule | What it means in practice |
|---|---|---|
| 1 | **Exclude the 15 confirmed duplicates from the eligible population.** | Remove only the later ticket of each confirmed pair. These are the tickets whose `resolution_category` contains "duplicate", so this matches the reference eligibility rule in the README. |
| 2 | **Keep the 4 probable duplicates in the data, but flag them.** | Do not delete or relabel them. Add a flag so they can be switched in or out of any calculation. |
| 3 | **Calculate both metrics twice:** with and without the 4 probable duplicates. | Report both results side by side. The difference shows how much the uncertainty matters. |
| 4 | **Keep overlapping investigations separate from post-resolution repeat investigations.** | A ticket opened while an earlier ticket on the same problem was still open is an *overlap* (possible duplicate). A ticket opened *after* the earlier ticket was resolved is a *repeat investigation candidate*. The two are never counted in the same bucket. |

## 4. Definitions used

- **Overlapping ticket:** a later ticket on the same shipment, created after the earlier ticket and before
  the earlier ticket's `initial_resolution_at`, or during one of its reopened periods (from `Reopened` to the next
  `Resolved` in the status history).
- **Post-resolution repeat candidate:** a later ticket created after the earlier ticket's `initial_resolution_at`
  and linked to the same investigation (same `exception_id`, a `parent_ticket_id`, or a `Continuation` exception).
- **Confirmed duplicate:** an overlapping later ticket labelled "duplicate" by the agent and tied to the earlier
  ticket by a parent link, the same `exception_id`, or a shipment with only one exception.
- **Probable duplicate:** an overlapping later ticket with no duplicate label, the same exception (or a blank
  exception with only one candidate on the shipment), the same category, and created within 2 hours.

## 5. Tickets affected

**Confirmed duplicates: excluded (later ticket only)**

| Later ticket (excluded) | Original ticket (kept) |
|---|---|
| NSD-TCK-104288 | NSD-TCK-104287 |
| NSD-TCK-104290 | NSD-TCK-104289 |
| NSD-TCK-104310 | NSD-TCK-104309 |
| NSD-TCK-104317 | NSD-TCK-104315 |
| NSD-TCK-104375 | NSD-TCK-104374 |
| NSD-TCK-104402 | NSD-TCK-104401 |
| NSD-TCK-104482 | NSD-TCK-104481 |
| NSD-TCK-104712 | NSD-TCK-104711 |
| NSD-TCK-104949 | NSD-TCK-104948 |
| NSD-TCK-105022 | NSD-TCK-105021 |
| NSD-TCK-105100 | NSD-TCK-105099 |
| NSD-TCK-105149 | NSD-TCK-105148 |
| NSD-TCK-105224 | NSD-TCK-105223 |
| NSD-TCK-105235 | NSD-TCK-105234 |
| NSD-TCK-105276 | NSD-TCK-105275 |

**Probable duplicates: kept and flagged (later ticket only)**

| Later ticket (flagged) | Original ticket (kept, not flagged) | Minutes apart |
|---|---|---|
| NSD-TCK-105068 | NSD-TCK-105066 | 17 |
| NSD-TCK-104901 | NSD-TCK-104900 | 28 |
| NSD-TCK-104466 | NSD-TCK-104464 | 32 |
| NSD-TCK-105152 | NSD-TCK-105151 | 42 |

## 6. What this record does not decide

- It does not decide how to treat the 45 tickets with a blank `exception_id` (except the 2 already in this register).
- It does not decide how to treat the 3 tickets with a broken `exception_id`.
- It does not set the reopening-rate or repeat-investigation rules beyond rule 4. Those come next.

## 7. Process findings raised

1. There is no duplicate check when a ticket is created. Tickets for the same problem arrive through different
   routes (automatic alert, daily report, customer email) and nothing warns the agent.
2. Closing a ticket as a duplicate does not require a link to the original ticket. Only 9 of the 15 confirmed
   duplicates point back to it.
3. Duplicate work is real cost: about 15 hours of active investigation time was spent on the 19 later tickets.
