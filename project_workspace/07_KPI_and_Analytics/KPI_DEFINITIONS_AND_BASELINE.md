# KPI framework (PRD-007)

**Status:** Proposed measurement plan, not contractual targets or achieved benefits. All baselines refer to simulation records or stakeholder estimates, not actual production data.

| Measure | Definition | Reference | Proposed pilot hypothesis / gate |
|---|---|---|---|
| Active information lookup | Active lookup minutes / applicable eligible tickets; verify activity definition/denominator | 18.9 min, previously reported, preliminary | 50% reduction to 9.45 min |
| Active reconciliation | Active reconciliation minutes / applicable eligible tickets; distinct population | 31.9 min, previously reported, preliminary | 50% reduction to 15.95 min |
| Active workload | Sum logged active work minutes, excluding waiting; deduplicate activity IDs | 1,062.4 hours/90d reported preliminary; prior estimates differ | Reconcile source and denominator; no committed reduction |
| 14-day reopening | Eligible distinct tickets with validated reopen within 14 days / eligible resolved tickets (DR-001/002) | 114/1,000 = 11.4%, reproduced from derived registers | Baseline reference; no approved reduction target |
| Intervention lead time | Time from actionable signal/detection to agreed customer response deadline; define what is actionable and eligibility | Unknown | +25% proposed only after baseline/methodology |
| Proactive detection | Eligible proactive investigations / all eligible investigations | Meridian 35% reported estimate; no valid cohort denominator | Measure only once whole cohort supplied; no approved target |
| Alternative-source investigation active time (CR-003) | Active minutes spent finding/verifying replacement source per eligible store shortage investigation; compare equivalent tasks before/after, separate waiting | Unknown | Lower active time, no numerical target approved |
| Manual manager verification calls (CR-003) | Count actual verification calls/manual contacts per eligible store shortage investigation; distinguish from ordinary transfer execution contacts | Unknown | Fewer verification contacts without unsupported recommendations; no numerical target approved |
| Recommendation correctness (CR-003) | Correct eligible source/quantity/rule and donor-protection evaluations / evaluated recommendations against customer-adjudicated evidence; separately count verified recommendations / eligible cases and unknown/withheld cases | Unknown | Proposed evaluation gate; customer rules, denominators and acceptance thresholds must be agreed; no claimed results |
| Interrupted investigation repeat lookup (CR-004 Should) | Repeat active lookup minutes / eligible resumed investigations; compare equally interrupted tasks, measure successful authorised resume and waiting separately | Unknown | Reduced repeat work if enabled; no numeric target or validated baseline |
| Navigation and unassisted task completion (D-23) | Meaningful transitions per eligible task (report incomplete separately); unassisted completed tasks / eligible attempted tasks | Unknown | Fewer unnecessary transitions; NFR-026 90% unassisted is provisional |
| Activation and repeat meaningful usage | Eligible users completing defined first task / entitled intended users with opportunity; repeat meaningful task users / eligible activated users with repeat opportunity (agreed windows) | Unknown | Understand adoption by role/tenant; no committed target; avoid sign-in-only measure |
| AI material facts with evidence | Supported material factual claims / material factual claims on approved adjudicated set | TBD | 100% evidence coverage and valid references, zero unsupported material claims on evaluated tests |
| AI security | Count unauthorised disclosures during evaluated negative tests | TBD | Zero on test set; not assurance of zero production risk |

Do not sum lookup and reconciliation averages, infer elapsed time savings from active time, or equate capacity with cash savings. Use fixed 90-day analysis window where applicable, explicit ticket/exception/shipment grain, fair reopening exposure, documented inclusion/exclusion and sensitivity. No generated operational evidence. Customer baseline and target approval required.

## Northstar sensitivity (recomputed from supplied eligibility and event validation registers, not direct source-event revalidation)

| Scenario | Probable duplicates | Follow-up | Numerator | Denominator | Rate |
|---|---|---|---:|---:|---:|
| A1 | Included | Extraction | 120 | 1000 | 12.00% |
| B1 | Excluded | Extraction | 120 | 996 | 12.05% |
| A2 | Included | 14 days | 114 | 1000 | 11.40% |
| B2 | Excluded | 14 days | 114 | 996 | 11.45% |

See [DR-001/002](../13_Change_and_Decision_Records/) and [source restoration](../04_Customers/SOURCE_RESTORATION_2026-12-18.md). Original v0.2 KPI file remains on the phase-1 branch.

[PX-001 risk, evaluation and growth trace register](PRODUCT_RISK_EVALUATION_TRACE_REGISTER.md) provides the proposed risk mapping, metric/evidence boundaries, instrumentation and review process. No live result or additional target approval.
