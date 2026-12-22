# UX-006: Screen 4 risk alerts list

Status: Awunti Elan approved CR-002 store shortage estimate and successful replacement receipt notification amendments; overall screen layout direction subsequently approved by PM and conditionally reviewed by simulated VP (D-24, PRD v1.4). Screen 3 Option B is approved design direction. No operational alert generated, no customer rules approved, no user tests run. PRD v1.2 FR-010–012.

## Goal

Give the Inventory Planner and Operations Manager a single in-app view of entitled rule-triggered shipment/disruption and inventory risks, allowing triage and navigation to evidence before deciding an action in existing tools.

## Design

Header: Alerts and operational updates with clearly defined authorised customer/workspace context. Two distinct views: Risk alerts and Stock replacement updates. Proposed filter controls: record type (shipment or SKU/location), severity, confidence, and permitted scope; exact taxonomy and values depend on customer-approved policies. Show only authorised alerts, with no cross-tenant information. Do not equate risk queue with all exceptions or source discrepancies.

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

## CR-002 (PM-approved)

Risk alerts include a deterministic estimated store/SKU shortage based on actual authorised store stock and demand/requirements inputs and customer-approved rule/horizon; show rule-derived estimate, units and source timestamps, and no unsupported shortage claim. No prediction model or fabricated input.

Stock replacement updates are a separate positive notification view, not a risk queue. Display source warehouse or alternative store, destination store, SKU, requested/received quantity and units, actual receipt timestamp, status (confirmed complete, partial or unconfirmed) and source evidence. Confirm complete only with matching destination receipt and quantity under an approved rule. No complete delivery claim from carrier status alone; no automatic closure or stock adjustment. Link to Screen 5 receipt details.

In-app alerts and receipt notifications mandatory; email is Should, subject to privacy review and later decision. Acknowledgement, assignment, escalation and notification routing remain customer policy/requirements decisions. Private saved investigation progress was separately approved as CR-004 (Should) in PRD v1.4; it does not acknowledge, assign or close alerts. Atlas is read-only to source systems. No automated replenishment, redirection or cancellation.

## Review criteria

- Users can distinguish a risk rule's detected time, impact severity, and evidence confidence.
- Users can inspect triggering evidence by opening Screen 5; no unsupported alert, misleading countdown or predictive probability.
- Empty, not evaluated, missing inputs and unavailable sources remain distinct; no false all-clear.
- Filters and navigation do not reveal another tenant or restricted record. Technical access tests remain required.
- Prioritisation and deduplication rules need customer validation; no alert routing or escalation policy approved.

CR-002 and screen layout direction approved; distinguish not evaluated/limited coverage, no accessible alerts, and evaluated no-match only for verified permitted scope. Detailed visual prototype, policy, usability and technical validation remain pending.
