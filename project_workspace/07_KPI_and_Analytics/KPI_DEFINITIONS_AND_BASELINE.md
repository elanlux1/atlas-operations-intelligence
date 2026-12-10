# KPI Definitions and Baseline Status

**Status:** Draft measurement specification. No KPI targets approved.  
**Rule:** Define event boundaries and source fields before calculating baselines.

| KPI | Proposed definition | Required events / fields | Current baseline status |
|---|---|---|---|
| Active investigation time | Sum of active work intervals from first substantive investigation action to verified resolution, excluding waiting intervals | Investigation start/stop, actor, activity type, resolved event | Northstar estimate about 22 min per manually investigated case; not telemetry |
| Elapsed resolution time | Verified resolution timestamp minus exception/ticket creation timestamp | Created, resolved, reopened timestamps | Waiting may add 1–3+ hours per stakeholder; no measured baseline |
| Manual investigation rate | Manually investigated eligible exceptions divided by all eligible exceptions | Exception population, eligibility flag, investigation linkage | Northstar estimate 400 manual investigations / 1,000 exceptions; needs validation |
| Reopen rate | Distinct resolved tickets reopened within defined window divided by resolved tickets eligible for that window | Ticket ID, parent/related shipment ID, status history, reopen event, observation window | Unknown; reasons inconsistently categorised |
| First-time resolution | Eligible cases resolved without reopen/repeat investigation during defined follow-up window divided by eligible resolved cases | Resolution event, reopen/repeat event, window | No formal KPI identified; 72% is illustrative only |
| Evidence completeness | Investigations with required evidence fields and source references divided by eligible investigations | Investigation ID, source records, evidence flags | Unknown |
| Discrepancy detection quality | Correctly identified material discrepancies versus adjudicated reference cases | Labelled ground truth, model/rule outputs, adjudication | Unknown; requires evaluation dataset |
| Proactive communication rate | Relevant exceptions communicated before customer inquiry divided by relevant exceptions | Exception created, customer inquiry, outbound communication timestamps | Approx. 30% stakeholder estimate for communication; not resolution before inquiry |

## Northstar workload arithmetic
- 400 manual investigations/month × 22 minutes = 8,800 minutes = 146.7 active hours/month.
- 146.7 hours × estimated CAD $38/hour = approximately CAD $5,573 labour-capacity equivalent/month.
- This is not cash savings, avoidable cost or verified financial benefit.

## Excluded hypothetical scenario
100 reopened cases × 15 minutes = 25 hours was an exercise assumption only. Neither input is confirmed. Do not include in the baseline or business case.

## Prior illustrative targets not approved
- 25 minutes to 5 minutes lookup/investigation
- 72% first-time resolution
- Under 5% reopen rate
- 30% to 80% proactive activity

These are brainstorming examples, not evidence-based baselines or commitments.

## Baseline validation requirements
1. Obtain authorised ticket export/status history and event audit data.
2. Link tickets to shipments and detect duplicate tickets.
3. Separate explicit ticket reopens from newly created repeat tickets.
4. Categorise reopen/repeat causes (e.g. delayed sync, conflicting update, missing information, incorrect conclusion, unclear ownership).
5. Separate active work time from waiting time.
6. Agree inclusion/exclusion rules, observation windows and cohort.
7. Document missingness, data quality and source lineage before publishing any KPI.

## Counting unit and exception episode rules

The approved simulation schema uses one exception record per distinct exception episode, linked to one shipment. A shipment can therefore contribute multiple exception episodes. KPI definitions must explicitly identify their unit of analysis:

- Shipment-level metrics count distinct `shipment_id` values.
- Exception-level metrics count distinct `exception_id` values.
- Ticket-level metrics count distinct `ticket_id` values.
- Investigation workload may be reported by exception episode and by ticket, but the chosen denominator must be explicit.

Do not treat multiple system updates for one unresolved issue as multiple exception episodes. A materially new issue after resolution may be represented as a new episode, linked to the earlier episode when recurrence is confirmed. Exception lifecycle and ticket lifecycle must be measured separately. The source-system definition of an episode and resolution remains unvalidated.
