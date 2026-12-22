# UX-005: Screen 3 evidence comparison review

Status: Emily Rodriguez (simulated UX lead) proposes the layout for PM review. Screen 2 revised design approved by Awunti Elan. No source records, results, metrics, rule configurations or customer evidence fabricated. User testing and technical feasibility pending. PRD v1.1, FR-004–007, FR-009 and FR-012.

## Goal

Help an investigator understand exactly which information differs, whether it is genuinely comparable, and which observation may be relied upon under the customer's approved field-specific rule. Do not select one source universally or hide its alternatives.

## Proposed layout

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

Proposed layout and labels require PM review, then representative user validation. No real evaluation performed. Screen 4 risk alerts follows PM review.
