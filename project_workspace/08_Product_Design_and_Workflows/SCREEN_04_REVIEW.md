# UX-006: Screen 4 risk alerts list

Status: Emily Rodriguez (simulated UX lead) proposes design for PM review. Screen 3 Option B is approved design direction. No operational alert generated, no customer rules approved, no user tests run. PRD v1.1 FR-010–012.

## Goal

Give the Inventory Planner and Operations Manager a single in-app view of entitled rule-triggered shipment/disruption and inventory risks, allowing triage and navigation to evidence before deciding an action in existing tools.

## Design

Header: Risk alerts and clearly defined authorised customer/workspace context. Proposed filter controls: record type (shipment or SKU/location), severity, confidence, and permitted scope; exact taxonomy and values depend on customer-approved policies. Show only authorised alerts, with no cross-tenant information. Do not equate risk queue with all exceptions or source discrepancies.

| Column | Meaning |
|---|---|
| Risk / triggered rule | Rule name or customer-approved category; no speculative prediction |
| Linked record | Authorised shipment/exception episode or SKU/location where supplied |
| Detected | Time the rule evaluated and produced an alert, not necessarily event occurrence |
| Severity | Customer-defined estimated impact/urgency; not the probability of risk |
| Confidence | Quality/reliability of the supporting evidence; not the impact |
| Evidence state | Source/input freshness or missing information where applicable |
| Open details | Inspect triggering evidence, rule version, uncertainty and linked investigation in Screen 5 |

If a rule has not been evaluated, source is unavailable or critical data is missing, show status/limitations; do not assert confirmed risk or infer a zero-risk state. No risk counts, high/medium/low definitions, field thresholds or severity values fabricated. Deduplicate equivalent alerts according to approved rules per episode; never merge distinct issues without approved linkage.

In-app alerts mandatory; email is Should, subject to privacy review and later decision. Acknowledgement, assignment, escalation, notification routing and saved investigation progress are not silently committed; remain customer policy/requirements decisions. Atlas is read-only to source systems. No automated replenishment, redirection or cancellation.

## Review criteria

- Users can distinguish a risk rule's detected time, impact severity, and evidence confidence.
- Users can inspect triggering evidence by opening Screen 5; no unsupported alert, misleading countdown or predictive probability.
- Empty, not evaluated, missing inputs and unavailable sources remain distinct; no false all-clear.
- Filters and navigation do not reveal another tenant or restricted record. Technical access tests remain required.
- Prioritisation and deduplication rules need customer validation; no alert routing or escalation policy approved.

PM review requested; prototype and user validation remain pending.
