# UX-003: Proposed usability and design-validation plan

Date: 2026-12-21. Not executed. No customer/user feedback, test participants, test results or operational records have been fabricated. The fictionally named UX lead is the proposed review role, not an actual approval.

## Goals and method

Review the low-fidelity flows with Operations Coordinators and Inventory Planners first, then Operations Manager, Customer Service Agent and System Administrator. Request customer-provided tasks and existing admissible records; for any unavailable scenario, review generic UI state labels and leave real validation pending. Use moderated task walkthroughs and neutral prompts; do not coach users. Record task result, observed errors, active time and user comments with permission. Propose sample size and recruitment with UX/customer before testing; no sample claims today.

| Task | Persona | Success condition | Traceability |
|---|---|---|---|
| Find existing authorised record by ID | Coordinator | Correctly selects record/episode without assistance | FR-002–003 |
| Locate stock by SKU or store/warehouse ID | Inventory Planner | Selects authorised SKU/location stock records; distinguishes units, measure, provenance, freshness and unknown without inferring quantities | FR-002–005, FR-012 |
| Resume an interrupted investigation (Should, if enabled) | Coordinator / Inventory Planner | Saves private authorised context, resumes under fresh access/evidence, distinguishes draft notes from source facts and stale recommendation, understands save failure | FR-003, FR-004–007, FR-010, FR-012 |
| Inspect shipment tracking | Coordinator / Customer Service Agent | Locates TMS plan and carrier-reported reference/status/location/last event/ETA where supplied, distinguishes planned vs reported timestamps, identifies missing/stale evidence, verifies source | FR-001, FR-003–007, FR-012 |
| Interpret missing/stale/unavailable data | Coordinator / Planner | Explains what is known, unknown and how to verify | FR-004–005 |
| Investigate cross-source conflict | Coordinator / Planner | Finds information needing attention from Option B, opens full evidence, locates original values, timestamps and authority rule or explains unresolved state; can inspect all evidence when no issues are evaluated | FR-006–007 |
| Verify optional AI summary | Coordinator | Checks material factual claims against accessible source refs; continues without AI if unavailable | FR-008–009 |
| Investigate rule-based risk alert | Planner / Manager | Explains rule trigger, severity and confidence separately, opens evidence | FR-010–011 |
| Interpret store shortage estimate | Inventory Planner | Identifies store/SKU inputs, quantities/units, horizon and rule estimate; distinguishes estimated shortage from observed stockout and unknown inputs | FR-010, FR-004–005 |
| Compare and assess transferable stock and recommendation | Inventory Planner | Identifies donor stock measure and units, as-of transferability, protected donor constraints, rule/version and evidence; distinction between unverified/zero; verifies suggested source/quantity limits and refresh, understands no reservation or guaranteed delivery | FR-002/003/010, FR-004–007, FR-012 |
| Verify replacement receipt update | Inventory Planner / Manager | Checks warehouse/alternative store and destination, SKU, requested vs received quantities, actual receipt evidence; distinguishes complete, partial and unconfirmed | FR-011, FR-004–005, FR-012 |
| Diagnose source availability and freshness | Administrator | Distinguishes connection/retrieval state from event freshness and unknown telemetry; can inspect permitted issue context without secrets | FR-001, FR-004–005, NFR-027 |
| Inspect rule and audit context | Administrator | Identifies applicable approved rule/version or unresolved state; inspects only authorised audit metadata with no sensitive or cross-tenant information | FR-007, FR-012, NFR-017, NFR-024 |
| Inspect permitted data safely | Administrator / all | No unauthorised data or existence disclosed; permissions validated by technical/security tests | FR-012 |

## Proposed measurement and exit criteria

- Record completed without help / eligible attempted core tasks; PRD proposes 90% core-task completion without help, not an approved performance result or statistically established threshold. Define user/task denominator and target feasibility before measurement.
- Compare discrepancy-first and source-first task flow during user validation; assess active time, missed issues, evidence interpretation accuracy, and need for help. Capture failure points and accessibility issues. Do not claim lookup/reconciliation savings without comparable measurement.
- Compare alternative-stock task with existing manual workflow for steps, active time and manager calls per eligible investigation; test quantity/eligibility correctness, stale/inaccessible evidence and no automatic action using existing admissible records only. No baseline or measured improvement yet.
- If CR-004 enabled, evaluate task resumption and repeat active lookup time per eligible interrupted investigation, truthful save state, revocation, retention and note/source separation. No results claimed.
- Review D-23 simplified navigation using comparable current-workflow and proposed task walkthroughs. Count meaningful transitions, active time and unassisted completions for eligible attempted tasks, distinguish incomplete/unknown, capture accessibility/help and rework. Evaluate real permitted adoption only if pilot authorised, accounting for eligible task opportunity. See [PX-001](../07_KPI_and_Analytics/PRODUCT_RISK_EVALUATION_TRACE_REGISTER.md) for risks, metrics and review cadence.
- Evaluate keyboard focus, contrast, semantics, zoom/reflow and screen reader access against the proposed WCAG 2.2 AA target; technical accessibility review later.
- User tests alone cannot prove access control, AI grounding, alert correctness or source integration. Route those to engineering/AI/security evaluation.
- Exit to detailed design: PM and simulated UX lead review task flow, screen structure, labels and scope; representative users validate or identify necessary changes; customer/engineering/security confirm unresolved dependencies or record explicit open gates. PM direction approval and simulated VP design review recorded D-24; this satisfies direction handover only. Complete user/technical/security validation and obtain separate implementation approval before committing delivery.

## Open decisions

Task vocabulary, desktop/mobile needs, actual fields and source availability; customer-defined authority, freshness and discrepancy rules; role permissions and alert routing/acknowledgement; severity and confidence presentation; optional summary interaction and citation detail. Request actual customer information where required; never create missing data. No user tests performed yet.
