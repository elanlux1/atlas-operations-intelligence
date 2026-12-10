# Analysis tasks: Atlas Operations Intelligence (fictional dataset)

You are the AI Product Manager. Work through these tasks yourself. No answers are provided.
The dataset is fictional. Present your results as findings *from synthetic discovery data*, never as Northstar facts.

## Metric documentation template (required for every metric)

Copy this block for each metric you produce:

```
Metric name:
Question it answers:
Unit of analysis:        (ticket / reopen event / shipment / exception episode / investigation event)
Numerator:               (exact rule + count)
Denominator:             (exact rule + count)
Result:
Observation period:      (window, follow-up rule, extraction timestamp)
Inclusions/exclusions:   (and why)
Files and fields used:
Data limitations:        (which data quality issues affect it, and in which direction)
Sensitivity check:       (result under at least one alternative, defensible definition)
Confidence:              (High / Medium / Low, with a reason)
```

---

## Task 1: Ticket reopening rate
Calculate the share of eligible, initially resolved tickets that were formally reopened **at least once**.
- Build the eligible population from `README.md` section 4.1 and show the count left after each filter.
- Count unique tickets, not reopening events.
- Decide whether reopenings after a fixed window (for example 14 days) should count, and show both versions.

## Task 2: Repeat-investigation rate
Calculate the share of investigated shipments that received a new ticket for the same investigation after an earlier
ticket was resolved.
- Apply the reference rule in `README.md` section 4.3.
- Separately list the candidate repeat tickets that the reference rule cannot classify because links are missing.
  Decide how to treat them and show the rate under at least two treatments.
- Prove that genuinely new exception episodes are not counted.

## Task 3: Shipment-level rework rate
Define and calculate a shipment-level rework measure: shipments with any formal reopening **or** any repeat
investigation.
- Show the overlap between the two groups (both, reopen only, repeat only).
- Explain why the result is not simply Task 1 + Task 2.

## Task 4: Tickets reopened multiple times
Identify tickets reopened more than once.
- Show the distribution of reopenings per ticket.
- Check that `reopen_sequence` agrees with the order of `Reopened` transitions in the status history.

## Task 5: Time between resolution and reopening
For each reopening event, calculate the time since the resolution it undid.
- Report the distribution (median, percentiles, buckets) separately for first and later reopenings.
- Explain which timestamp you used for the resolution and why (see data quality notes section 6).

## Task 6: Most common reopening triggers and reasons
- Standardise `reopen_reason` and `reopen_trigger` into a clean taxonomy. Publish your mapping table.
- Rank triggers and reasons and cross-tabulate them.
- State whether you counted events or tickets, and why.

## Task 7: Unknown or undocumented reasons
Calculate the share of reopening reasons that are missing, unknown or insufficiently documented.
- Use the "documented reason" rule in `README.md` section 4.3, then test a stricter and a looser version.
- Discuss how the gap limits any conclusion about root causes.

## Task 8: Workload, reopened vs non-reopened tickets
Compare investigation workload between eligible tickets that were reopened and those that were not.
- Use events per ticket, active minutes per ticket, and number of distinct agents and teams per ticket.
- Split reopened tickets' workload into "before first reopening" and "after first reopening".
- Comment on whether the comparison is fair (ticket age, category mix, priority).

## Task 9: Active time vs waiting time
Separate hands-on investigation time from waiting time.
- Report both by activity type, exception category and team.
- Explain why adding them up to "total effort" would be misleading.
- Estimate the share of workload that is rework, and label any unit cost you use as an assumption.

## Task 10: Teams with frequent ownership handoffs
- Count handoffs per ticket from all three ownership sources (see data quality notes section 4) and reconcile them.
- Identify which team-to-team handoff paths are most common, and whether handoffs are associated with reopening.
- Note: association is not causation. Say what extra evidence you would need.

## Task 11: Possible duplicate tickets
- Define a duplicate-detection rule (for example same shipment, same episode or category, created within N minutes).
- List the candidates, separating those already closed as duplicates from unmarked ones.
- Show how unmarked duplicates affect the denominators in Tasks 1 and 2.

## Task 12: Does the data support a reliable business case?
Write a one-page assessment for a steering group:
- Which of the brief's four illustrative findings (≈1,000 eligible tickets, ≈12% reopening, ≈9% repeat investigation,
  ≈40% undocumented reasons) the data supports, and under which definitions.
- The data quality issues that most threaten confidence, sized.
- What can be claimed now, what cannot, and what extra data or process change would be needed (for example a mandatory
  reopen-reason field) before AI investment can be justified.
- Keep evidence separate from assumptions. Do not present any monetary figure as fact.

---

## Hand-in checklist
- [ ] Metric template completed for every metric
- [ ] Data quality decision log (issue, detection, count, treatment, impact)
- [ ] Mapping tables for categories, reasons, triggers, teams and activity labels
- [ ] Reproducible code or query file
- [ ] Task 12 assessment
