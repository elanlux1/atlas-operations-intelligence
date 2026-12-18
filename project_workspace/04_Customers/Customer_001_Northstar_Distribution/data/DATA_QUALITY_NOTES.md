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
| NSD-TCK-105151 | NSD-TCK-105152 | SYN-SHP-2631913 | 42 minutes | Same category and priority; different agents in the same team; no parent link on the later ticket; parallel work for about two days. The full-dataset scan classified this as a **probable duplicate** under the defined rule (same category, same exception or single candidate, and within two hours). The different carrier PRO numbers remain evidence to validate with the team. |

**Observed effort:** the three later Group C tickets contain 90 logged active-investigation minutes in total (28, 29 and 33 minutes respectively). This is the effort logged on those later tickets only, not a calculation of total duplicated effort across both tickets in each pair.

**Other observations:** no formal reopening event was recorded on the three later Group C tickets. Earlier ticket NSD-TCK-104900 has two reopening events. The pairs were created before the earlier tickets were resolved, so they do not meet the project's strict definition of a new ticket created after a prior investigation was resolved. Keep this intake-overlap pattern distinct from repeat investigation and formal reopening.

**Potential process hypothesis:** multiple intake channels (for example automated alerts, daily reports and customer emails) may create parallel tickets without an effective duplicate check. Treat this as a hypothesis to validate with Northstar, not an established process fact. Conflicting operational findings or customer communications may also create customer-facing risk.

**Disposition at this stage:** the later full-dataset scan supersedes the preliminary Group C-only assessment. NSD-TCK-105100 remains confirmed, and NSD-TCK-104901 and NSD-TCK-105152 are classified as probable under the consistent all-ticket rule. See section 15 for the complete scan. No reopening or repeat-investigation rates are calculated in this note.

## 15. Investigation note: full-dataset overlapping-ticket duplicate scan

**Scope:** all 1,169 ticket records were screened for pairs on the same shipment where a later ticket was created while an earlier ticket was still open. Earlier-ticket open periods were assessed from creation to `initial_resolution_at` (or extraction time when that timestamp was blank), plus any reopened periods from a `Reopened` status transition to the next `Resolved` transition. The scan identified 19 candidate pairs. This is an overlap/parallel-intake analysis, not a reopening-rate or repeat-investigation calculation.

**Classification rules used:**
- **Confirmed:** the later ticket's resolution category marks it as duplicate, and it is tied to the earlier ticket by a parent link, the same `exception_id`, or a shipment with only one recorded exception.
- **Probable:** not marked duplicate, but same exception (or a blank exception reference with one candidate), same category, and created within two hours.
- **Inconclusive:** overlapping pair with different exceptions or categories, multiple candidates, or a gap over two hours.

The two-hour threshold is an explicit analysis choice. All 19 identified pairs were created 8 to 42 minutes apart, so none was close to that threshold. The threshold should still be documented and revisited if the method is reused on another dataset.

**Results:**
- Candidate pairs: 19
- Confirmed duplicates: 15
- Probable duplicates: 4
- Inconclusive: 0

**Later-ticket IDs:**
- Confirmed (15): NSD-TCK-104288, 104290, 104310, 104317, 104375, 104402, 104482, 104712, 104949, 105022, 105100, 105149, 105224, 105235, 105276.
- Probable (4): NSD-TCK-105068 (17-minute gap), 104901 (28-minute gap), 104466 (32-minute gap), 105152 (42-minute gap).

The detailed pair-level evidence is recorded in the analysis output named `Northstar_duplicate_ticket_candidates.csv`. That CSV was not independently inspected as part of this log update; the summary below reflects the analysis results supplied for documentation.

**Cross-checks and evidence:**
- The scan found all 15 tickets whose resolution category marks them as duplicate; no marked duplicate was missed by the overlap scan, and no additional marked duplicate was found outside it.
- Sixteen pairs share the same `exception_id`. In three pairs (later tickets NSD-TCK-104901, NSD-TCK-105100 and NSD-TCK-105152), the later ticket has a blank exception reference and the shipment has one recorded exception.
- Nine of the 15 confirmed later tickets have a `parent_ticket_id` link to the earlier ticket; six marked duplicates do not.
- Ten of the 19 pairs were opened by different teams.
- Every later ticket had 3 to 6 investigation activities logged before closure.
- Logged active investigation effort on later tickets: 769 minutes for confirmed duplicates and 125 minutes for probable duplicates, 894 minutes total (14 hours 54 minutes, approximately 15 hours). This measures only the later tickets' logged activity, not total effort across both tickets in each pair.
- No pair was created during an earlier ticket's reopened period; all observed overlaps occurred during the earlier ticket's initial investigation.
- Replacing `initial_resolution_at` with the status-history `Resolved` timestamp did not change any pair's classification.
- No second ticket on the same shipment was created within 24 hours after the earlier ticket was resolved. Under the project's definition, post-resolution cases belong in the separate repeat-investigation analysis, not this overlap scan.

**Updated Group C assessment:** NSD-TCK-104901 and NSD-TCK-105152 are now probable duplicates under the full-dataset rule. NSD-TCK-105100 remains confirmed. The broader scan also identified two additional probable pairs involving NSD-TCK-104466 and NSD-TCK-105068; both share the earlier ticket's `exception_id` and were worked and resolved as ordinary tickets rather than marked duplicate.

**Process observations and limits:**
- The presence of overlapping tickets from different intake channels is consistent with a possible gap in duplicate detection at intake. The extract alone does not prove that no duplicate check exists. Validate the actual intake controls and workflow with Northstar before recording this as a confirmed process failure.
- Six marked duplicate tickets lack a parent link. This shows that a parent link was not consistently populated in these records; it does not, by itself, prove that the ticketing process does not require one. Confirm the system rule and team practice with the data owner.
- The four unmarked probable duplicates are inferred by the stated rule. Confirm them with the relevant agents or team leads before treating them as definitive.
- This analysis only covers tickets opened while an earlier ticket was still open. It does not identify or count post-resolution repeat investigations.

**Disposition:** retain all source records unchanged. Keep the 15 confirmed and 4 probable pairs in the duplicate-candidate register, with the classification and evidence preserved. For future metric work, apply the existing duplicate exclusion rule to records explicitly marked duplicate. Flag the four probable cases and run sensitivity analysis with and without them rather than silently excluding them. Do not calculate reopening or repeat-investigation rates from this scan.


## 16. Reopening methodology and baseline (2026-12-11)

Simulation decision DR-001: exclude only the 15 confirmed later duplicate tickets; flag four probable later tickets and report sensitivity with and without them. Original tickets remain subject to all other eligibility rules. Keep overlapping investigations distinct from post-resolution repeat investigations.

DR-002: ticket-level denominator includes tickets created from 2026-09-01 inclusive to 2026-11-30 exclusive (UTC), with a nonblank initial resolution no later than 2026-11-16 06:00 UTC, excluding confirmed duplicates. Blank or broken exception references alone do not disqualify a ticket. Extraction: 2026-11-30 06:00 UTC. Numerator counts distinct eligible tickets with at least one valid formal reopening after initial resolution, matched to a Reopened status event, no later than extraction. Validate previous resolution, event sequence and timestamps; flag failures without altering source data.

Reported sequential eligibility counts: 1,169 starting; 30 outside window; 59 missing initial resolution; 65 after cutoff; 15 confirmed duplicates; 1,000 eligible including probable duplicates; 996 excluding four probable duplicates. Eight closed tickets lack initial resolution timestamps. Version A includes 40 blank and three broken exception references.

| Scenario | Probable duplicates | Follow-up | Numerator | Denominator | Rate |
|---|---|---|---:|---:|---:|
| A1 | Included | Until extraction | 120 | 1000 | 12.00% |
| B1 | Excluded | Until extraction | 120 | 996 | 12.05% |
| A2 | Included | Fixed 14 days | 114 | 1000 | 11.40% |
| B2 | Excluded | Fixed 14 days | 114 | 996 | 11.45% |

Primary simulation KPI: A2, 11.4% of eligible tickets reopened within 14 days. Reported 150 valid events across 120 tickets; six first reopenings after 14 days. Probable duplicate exclusion changes rates by about 0.05 percentage points. Timing alone does not establish premature closure. Do not present a sampling margin of error without justified sampling assumptions.

Evidence status: figures are recorded from the submitted analysis and conversation; this repository update independently checks arithmetic only, not the underlying source CSVs or uploaded registers. Full source-event reconciliation and resolution timestamp sensitivity remain outstanding. No source data changed. All data synthetic.

Next task: profile raw reopen_reason and reason_confidence values and missingness, separating eligible from ineligible events, before normalizing categories or attributing causes. Repeat-investigation baseline and active workload analysis remain pending.


## 17. Reopening causes, closure readiness and workload (2026-12-12)

Reported analysis, not independently revalidated in this commit. DR-003 maps raw reasons without overwriting source data. Of 150 eligible reopening events, 90 have recognizable high/medium-confidence reasons and 60 lack sufficient documentation. Four operational categories (incomplete resolution, incorrect root cause, customer not updated, premature closure) account for 73/90 documented events. This is not proof of agent fault. Refined evidence review reported 19 independent matches, 9 partial matches, 6 contradictions, 66 insufficient and 50 not applicable. Closure readiness: 21 justified, 21 partly justified, 43 not justified, 65 unclear; criteria require customer policy confirmation. Preventability: 45 likely, 61 possible, 5 unlikely, 39 undetermined; analyst hypotheses, not causal findings.

Reported reopening workload: 150 episodes, 9,734 active minutes (162.2 hours), 304.7 waiting hours, mean elapsed resolution 17.6 hours. Likely-preventable group: 45 events, 46.3 active hours. At illustrative customer-reported CAD 38/hour, total active capacity equivalent approximately CAD 6,165 and likely group CAD 1,759 over 90 days. Neither is confirmed cash savings. Waiting time is separate; elapsed ticket duration is not shipment delay. Source workload register and reported 966-hour denominator require reconciliation.

## 18. Financial impact and preventability

Synthetic financial_penalties.csv (12 records, CAD 18,400) and customer_compensation.csv (10 records, CAD 6,200) total CAD 24,600 gross recorded. Prior relationship investigation found all 12 penalty shipments and exception references valid (exception master inspected from uploaded file), 11 direct ticket links consistent; PEN-009 candidate NSD-TCK-104266 remains unconfirmed. Compensation: 9 direct ticket and reopening links consistent; CMP-009 candidate NSD-TCK-104571, not confirmed; master shipment/exception validation outstanding. No source links imputed. Compensation reason column is named penalty_reason in source; preserve and document.

| Preliminary attribution | Penalties CAD | Compensation CAD | Total CAD |
|---|---:|---:|---:|
| Pre-existing | 5700 | 0 | 5700 |
| Likely original shipment problem | 1800 | 0 | 1800 |
| Potential reopening-related | 800 | 2050 | 2850 |
| Potential shared impact | 4850 | 2450 | 7300 |
| Unknown/conflicting | 5250 | 1700 | 6950 |
| Total | 18400 | 6200 | 24600 |

Pre-existing means recorded before first closure, not necessarily unavoidable. Approval time is not liability onset. Four shipments have both types of financial record; verify distinct ledger transactions. All financial records are synthetic and concentrated in September, so do not extrapolate as representative real customer losses.

Priority review (five financial records, four tickets):
| Records | Ticket | CAD | Potential intervention | Limitation |
|---|---|---:|---|---|
| PEN-008, CMP-005 | NSD-TCK-104417 | 1350 | ETA-only update before closure; closure readiness and deadline alert | Separate transactions and applicable deadline unverified |
| CMP-001 | NSD-TCK-104286 | 450 | Recorded update 07:53 after 07:00 deadline, before 08:00 closure; earlier alert | Contract and complete communications missing; reopening prevention alone cannot undo earlier missed deadline |
| CMP-006 | NSD-TCK-104416 | 400 | Ongoing investigation communicated shortly before closure; check unresolved work | Promised deadline missing |
| CMP-007 | NSD-TCK-104453 | 650 | Voicemail after recorded deadline, before closure; alert and verify outcome | Voicemail content and contractual requirement unverified |

Three evidence registers committed: customer_communication_history.csv (5 rows), sla_contract_rules.csv (22 rows), financial_approval_records.csv (22 rows). They are synthetic summaries/request registers, not original communications, signed contracts or ledger approvals. All contract clauses and transaction references blank; no separate transactions verified. Corrected count from reading SLA table: 15 populated deadlines and 7 blanks (11 penalties plus 4 compensation). Communication register timestamps are synthetic summaries and require original-log verification. Simulated Thomas requested Finance, Contracts, Customer Service and Operations validation; no real contact. CAD 2,850 (11.6% of gross recorded) is a priority opportunity, not proven avoidable loss. CAD 0 established as confirmed avoidable; this is not evidence that none could be avoided.

## 19. Product hypotheses and delivery handover

| Hypothesis | Purpose | Implementation hypothesis | Candidate KPI |
|---|---|---|---|
| SLA monitoring | Track applicable deadlines, alert owners and escalate before breaches | Deterministic rules, no AI required | SLA breach rate |
| Ticket closure validation | Check original issue, evidence, outstanding tasks and conflicting records before closure | Mandatory rules plus AI interpretation of notes; human review | Fixed-window reopening rate |
| Communication validation | Distinguish progress/ETA from final outcome, identify outstanding promises and inconsistent messages | Rules for deadlines, AI for language interpretation | Communication-related reopening rate |
| Cross-system reconciliation | Retrieve TMS/WMS/carrier records, detect conflicts and stale/missing evidence, apply approved field-level source-of-truth rules | Integrations and deterministic checks plus AI assistance | Active investigation time |
| Reopening intelligence | Retrieve original episode, prior work and resolution, compare changed evidence, suggest reason and next action; agent confirms | Record linkage plus AI summarization/reasoning | Reopened investigation active time |

These are unapproved hypotheses. Validate common needs with customers 002 and 003; test simpler rule-based alternatives and feasibility before MVP approval. No claim that proposed product would prevent all losses. Human review for consequential decisions.

If approved, Product Manager owns product value, PRD, prioritization, acceptance criteria and outcomes; Project Manager coordinates schedule, dependencies, resources and risks; Engineering Manager leads technical design and work allocation; UX, backend, data/integration, AI/ML, QA, security and DevOps/SRE collaborate. DevOps owns infrastructure, CI/CD and deployment support, not all feature implementation. Proposed sequence: discovery, approval, requirements, technical discovery, delivery planning, build/test, controlled deployment, pilot and outcome measurement. No delivery commitment or staffing approval implied.

## 20. Discovery checkpoint

Reusable methodology: project_workspace/PD-investigation.md. Proceed with customer 002 and 003 interviews and independent datasets while Northstar validation remains open. Outstanding: original communication/contract/ledger evidence, source reconciliation and timestamp sensitivity, repeat-investigation baseline, compensation master links, workload verification. No source CSVs changed in this update.

## 21. December 18 source and register restoration

Restored exact supplied exception master (1,865 rows, unique nonblank exception IDs) and previously missing analytical registers. Compared the 1,169-row eligibility register to exceptions: 1,121 valid references; 45 blank; 3 broken; none of the valid references had a shipment mismatch. Reproduced the four reopening scenarios using the restored derived eligibility and validation registers (A1 120/1,000; B1 120/996; A2 114/1,000; B2 114/996); all 150 validation-log entries marked Valid. This is a register-level check, not an independent rerun against all raw status/event files. Existing original records preserved without repairs. Historical generated source narratives/scenarios are not independent evidence and are barred from factual root-cause/preventability/financial claims. [Verification](../../SOURCE_RESTORATION_2026-12-18.md).
