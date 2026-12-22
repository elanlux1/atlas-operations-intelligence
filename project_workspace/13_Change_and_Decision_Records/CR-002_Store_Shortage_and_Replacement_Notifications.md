# CR-002: Store shortage estimation and replacement receipt notifications

Date: 2026-12-22. Fictional Atlas Operations Intelligence portfolio simulation.

| Item | Detail |
|---|---|
| Raised by | Awunti Elan, Product Manager, during Screen 4 UX review |
| Decision | Explicitly approved by Awunti Elan |
| Requirements | FR-010 (deterministic store/SKU shortage estimate); FR-011 (stock replacement receipt notification) |
| Baseline | PRD v1.2, conditional design/discovery only |
| Priority | Must in-app; email remains Should; no change to 5 MVP capabilities or 12 FR / 30 NFR totals |
| Limit | Existing/admissible customer data only; no predictive shortage model, fabricating stock/demand/receipt data, live system writes or automated replenishment |

**Rationale:** Meridian's Inventory Planner needs both early visibility of store stock risk and reliable confirmation that replacement stock was received, whether sourced from a warehouse or alternative store. A positive receipt update is an operational notification, not a risk alert. Carrier delivery status alone does not establish actual stock receipt or quantity.

**Validation dependencies:** store/SKU/location and transfer/receipt ID linkage, stock measure, units, store demand/requirements, rule/horizon/threshold and supply semantics, source timestamps/freshness, destination receipt authority, requested vs received quantities, partial/complete policy, deduplication and permission scope. Customer-approved formula, source access, UX tests and engineering/security validation are open. Confirmation does not autonomously close an investigation or resolve a stockout.

[PRD](../../docs/prd/PRD.md), [Screen 4](../08_Product_Design_and_Workflows/SCREEN_04_REVIEW.md), [Screen 5](../08_Product_Design_and_Workflows/SCREEN_05_REVIEW.md), [Traceability](../02_PRD_and_Requirements/REQUIREMENTS_TRACEABILITY.md). No new data generated. No approval of implementation or funding inferred.
