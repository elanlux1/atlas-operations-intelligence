# UX-009: Alternative stock comparison (proposal)

Date: 2026-12-22. Emily Rodriguez (simulated UX lead). PM authorised evaluation, not a feature or scope change. PRD v1.2 remains the conditional design baseline. No operational records, customer validation, integrations or implementation created.

## Problem and user story

An inventory planner investigating an estimated shortage may need to check the same SKU at more than one warehouse or store before deciding where to seek replacement stock. The PRD already enables authorised SKU/location search (FR-002) and source evidence inspection (FR-003–007). The proposed improvement reduces switching between the shortage alert and search, preserving the original store, SKU, estimate, evaluation horizon and source context.

As an Inventory Planner, I want to compare existing stock observations for the shortage SKU across authorised locations, so I can identify locations worth checking without treating a displayed quantity as permission to transfer it.

## Design options

| Option | UX flow | Scope and trade-off |
|---|---|---|
| A: Search shortcut | From the shortage detail, open inventory search with the existing authorised SKU prefilled; retain a way back to the alert. | Reuses existing FR-002 search; simplest fallback. Users inspect locations individually. Contextual navigation is proposed; review usability. |
| B: Contextual comparison (recommended) | From the shortage detail select Compare stock; see authorised existing SKU/location observations in one table within an investigation sub-view. Filter store/warehouse/all; inspect original evidence for each observation; return to shortage alert. | New explicit comparison experience requiring PM UX/scope approval and technical discovery; no automated ranking, allocation, or transfer. Potentially reduces navigation. |

Opening the view does not acknowledge, change or close the alert. The original alert evaluation time and source data remain distinct from later inventory retrieval times. Source inventory is displayed as observed, not a projection. 

## Proposed fields and states (no sample operational values)

| Group | Visible fields |
|---|---|
| Shortage context | Existing destination store, SKU, rule-derived shortage amount/units and horizon, evaluation timestamp and rule version when authorised and supplied |
| Search/filter | Same authorised SKU, all permitted locations or store/warehouse type; no inferred nearby location or unauthorised existence |
| Comparison | Location reference/type, source-defined stock measure, quantity and unit, reserved/committed or incoming observations only when supplied (not subtracted unless approved semantics exist), source reference and event/retrieval timestamps, freshness, conflicting/missing evidence status |
| Evidence detail | Raw authorised source facts, applicable authority rule and version if available; missing/unavailable/unknown not silently reconciled |
| Decision support | Human investigates locations in existing customer process; no recommended source, surplus calculation, transfer feasibility, route, ETA or cost claim without a separately approved rule and supplied evidence |

An empty table means no accessible observations were loaded or retrieved; never implies zero stock or no eligible alternative. Distinct time/units/measures must be clearly labelled. Do not rank, sum or compare as equivalent on-hand vs available vs transferable stock; incompatible or conflicting values remain distinct. Fresh available quantity is not proof of transferable quantity, which can depend on donor obligations, safety buffers, movement rules, lead time and receipt constraints. Do not show protected records, entity existence, hidden totals or out-of-scope location counts. A transfer occurs in the customer's existing system; FR-011 separately verifies actual destination receipt and matching quantities, not inferred resolution.

## Proposed acceptance criteria (not executed)

1. Given an authorised existing shortage alert, when opening comparison, then its existing SKU/context is preserved and only accessible matching observations appear, with location, measure, units, provenance and known times.
2. Given stock observations with different units, measure definitions, timestamps or sources, show their distinctions. Do not silently combine or rank incompatible observations.
3. Given missing or stale quantity/time, source unavailable or unresolved contradictory information, show appropriate status and permitted last-known evidence; no current or transferable quantity claim.
4. Given no accessible observations or revoked access, show a generic safe state; no confidential counts or locations exposed. Returning to the alert must respect current permissions.
5. Given any action in comparison, no source changes, transfer execution, stock reservation, new case or automatic alert resolution occur.

## Feasibility and validation gates

- Customer: confirm actual SKU identity mappings, location IDs/types and authorised location scope, stock measure semantics/units, freshness limits and data contracts. Do not request or generate new synthetic scenarios; use existing admissible discovery records or request missing customer inputs.
- Engineering: evaluate whether current read-only connectors and search endpoint can return authorised matching observations with provenance and acceptable query latency; pagination, stale/cached responses and access checks. No engineering estimate or integration success assumed.
- UX: task walkthrough using existing admissible records where appropriate, compare A and B on number of steps, active time and correct evidence interpretation. No results claimed. 
- Security: access consistently enforced at API/search, cached results and evidence detail; cross-tenant/location and revoked-access negative tests.
- Product: recommend B as read-only contextual UX enhancement, A as fallback if evidence/feasibility do not support B; any new allocation recommendation, transfer optimization, saved investigation progress or automation remains outside scope. Request explicit PM decision before updating the living PRD.

Traceability: FR-001–007, FR-010–012 (proposed extension to FR-002/003 navigation/comparison only; no requirement changes yet). No design-wide sign-off, local VS Code access, deployment or implementation approval.
