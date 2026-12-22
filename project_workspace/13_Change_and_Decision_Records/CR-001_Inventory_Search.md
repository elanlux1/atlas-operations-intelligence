# CR-001: Explicit inventory and stock search

Date: 2026-12-22. Project: fictional Atlas Operations Intelligence portfolio simulation.

| Item | Detail |
|---|---|
| Raised by | Awunti Elan, Product Manager |
| UX review | Emily Rodriguez (simulated UX lead) identified search omission during proposed screen review |
| Decision | Approved by Awunti Elan in the conversation |
| Baseline | PRD v1.0 design-approved snapshot superseded by v1.1 for design/discovery |
| Priority | FR-002 Must, unchanged |
| Scope | Search for permitted existing stock records by product/SKU ID, store/warehouse ID or combination |
| Related requirements | FR-001 (source feasibility clarification); FR-003 (read-only SKU/location result view); FR-004–007 and FR-012 (provenance/information integrity and authorisation) |
| Not approved | New integration contract, source data creation, stock edits, replenishment, predictive model, implementation or funding |

Rationale: the Inventory Planner persona requires direct access to stock evidence in the Meridian scenario. Previous FR-002 and search design only named shipment, exception and ticket identifiers; inventory visibility in a linked workspace did not guarantee inventory lookup. The amendment makes the capability explicit rather than assumed.

Acceptance/traceability: see [PRD v1.1](../../docs/prd/PRD.md), [traceability](../02_PRD_and_Requirements/REQUIREMENTS_TRACEABILITY.md), [wireframes](../08_Product_Design_and_Workflows/LOW_FIDELITY_WIREFRAMES.md) and [validation plan](../08_Product_Design_and_Workflows/UX_VALIDATION_PLAN.md).

Remaining gates: confirm allowed source/fields, SKU and store/warehouse identifier mapping, grain and definitions of on-hand/available/reserved stock, units, timestamps/freshness and per-tenant/location access. Do not invent missing inventory data or infer current stock from historical evidence. No customer, engineering or VP sign-off on this amendment is claimed. Original sources remain unchanged.
