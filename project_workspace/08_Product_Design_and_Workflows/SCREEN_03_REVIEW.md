# UX-005: Screen 3 evidence comparison review

Status: Awunti Elan selected Option B (discrepancy-first) as the design direction; retain Option A as the detailed evidence view. Not user validated. Screen 2 revised design approved by Awunti Elan. No source records, results, metrics, rule configurations or customer evidence fabricated. User testing and technical feasibility pending. PRD v1.1, FR-004–007, FR-009 and FR-012.

## Goal

Help an investigator understand exactly which information differs, whether it is genuinely comparable, and which observation may be relied upon under the customer's approved field-specific rule. Do not select one source universally or hide its alternatives.

## Approved design direction

Option B is the default investigation view: surface information requiring attention first (conflicts, missing/stale evidence, unresolved authority), then open the source-level evidence comparison (Option A) on demand. Provide All evidence, Timeline and linked-record navigation so users can inspect any authorised information without relying on issue detection alone. If evaluation is unavailable or incomplete, show Not evaluated/insufficient evidence, not zero issues or verified consistency. The intended reduced cognitive workload is a hypothesis, not a measured benefit. Saved investigation progress was subsequently approved separately as CR-004 (FR-003 Should, PRD v1.4); minimal private Atlas-owned draft context and fresh evidence on resume only. No source-system workflow writes or shared case management.

## Detailed evidence view (Option A)

Header: authorised entity (shipment/episode or SKU/location), selected field/event, and context. Provide a return to the investigation workspace. For inventory, specify source-defined quantity type, units, SKU, location and snapshot/event time before comparison.

Comparison table: columns for all relevant authorised source observations (e.g. TMS, WMS, carrier portal/feed for shipment; inventory system/WMS/store system where applicable). Display original value, source ID, field/event meaning, units if relevant, source event timestamp/timezone, retrieval/ingestion time, freshness and availability, plus inspectable source reference. Never invent absent source observations or link an unverified carrier portal URL. The table can show more than two observations where supplied.

Comparison outcome:
- Consistent: equivalent current observations agree under an approved comparison rule.
- Conflict: equivalent observations meet an approved discrepancy rule; preserve both/all original values.
- Not comparable: different semantic fields, event types, units, locations or meaningful time contexts (e.g. planned delivery date versus actual receipt; on-hand versus available quantity).
- Insufficient evidence / unresolved: missing, stale or inaccessible information, absent mapping or unapproved rule; disclose limitations without inferring which source is correct.

Field authority panel: applicable customer-approved authority rule, version, preferred observation (only if applicable and valid), supporting evidence, explanation and unresolved items. A missing/stale rule or source never becomes a conclusion. Distinguish source-level availability from field-level freshness. Actual rules, thresholds, mappings, statuses and connector access remain TBD; this is a design proposal.

Next step: human reviews the evidence and follows existing operational policy. No data correction, inventory adjustment, autonomous execution, source-system write or fabricated recommendation. AI is not required for deterministic comparison.

## Review criteria

- The Operations Coordinator can identify the selected shipment event and compare original compatible observations across TMS, WMS and carrier sources.
- The Inventory Planner can identify comparable stock observations by SKU, location, stock definition, unit and time.
- Both personas can distinguish mismatch from stale/missing/not-comparable observations, inspect provenance, and understand when an authority rule is unresolved.
- Tenant and role access applies to every source value, rule and reference; no unauthorised existence disclosure.
- A user can continue investigating without AI or an approved authority rule.

PM selected Option B with the detailed comparison retained. Representative user validation, exact labels, technical feasibility and customer-approved policies remain pending. No real evaluation performed. Screen 4 risk alerts proposed next.
