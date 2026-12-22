# CR-003: Alternative stock comparison and transfer recommendations

Date: 2026-12-22. Fictional Atlas Operations Intelligence portfolio simulation.

| Item | Detail |
|---|---|
| Raised by | Awunti Elan, Product Manager, during competitor-informed UX-009 review |
| Decision | Explicitly approved revised Option B and incorporation into PRD v1.3 |
| Requirements | FR-002/003 contextual comparison; FR-010 deterministic transferable-stock quantity and recommendation; supporting FR-001/004–007/012 |
| Baseline | PRD v1.3, conditional design and technical discovery only |
| Priority | Must within existing MVP-01/05; 5 capabilities, 12 FRs, 30 NFRs unchanged |
| Limit | Existing admissible/customer-provided evidence only; no stock reservation, allocation, transfer execution, automated replenishment, unsupported recommendation, or guaranteed arrival/current stock |

Rationale: Show how much each authorised alternative store/warehouse can transfer as of reliable data and immediately recommend an eligible source and quantity when approved rule inputs permit. Reduce manual calls to store managers and investigation time as hypotheses, not proven savings. Preserve the affected SKU, store, shortage amount/horizon, original inventory evidence and distinct stock measures.

Validation: Prefer valid source-defined available-to-transfer; otherwise use approved rules with compatible timely inputs and no double-counted deductions. Protect donor commitments, safety stock, local demand and movement constraints. Recommendation requires verified shortage, transferability, eligibility, unit/pack limits, relevant dispatch/arrival constraints, approved priority rule and provenance. Refresh/re-evaluate; invalidate on stale, contradictory, changed or inaccessible data. Distinguish verified zero from unknown; no guaranteed availability; transfer in customer's existing system and confirm actual receipt under FR-011 only. Request customer data gaps, never generate operational evidence. No customer/VP/security/engineering sign-off or implementation approval implied.

[PRD](../../docs/prd/PRD.md) | [UX-009](../08_Product_Design_and_Workflows/ALTERNATIVE_STOCK_COMPARISON_PROPOSAL.md) | [Traceability](../02_PRD_and_Requirements/REQUIREMENTS_TRACEABILITY.md)
