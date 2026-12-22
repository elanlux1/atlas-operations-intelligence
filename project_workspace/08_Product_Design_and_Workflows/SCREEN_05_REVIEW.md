# UX-007: Screen 5 alert and replacement detail

Status: PM Awunti Elan approved the Screen 5 design direction on 2026-12-22, proposed by Emily Rodriguez (simulated UX lead) under PRD v1.2. CR-002 approved by PM; no technical/customer validation or implementation approval. No operational records created.

## Risk alert detail

Identify authorised linked shipment/episode or store/SKU, rule name/version, evaluation timestamp, source event/ingestion timestamps, severity and confidence separately. Show triggering input facts and source freshness, why the rule triggered and any gaps. For estimated store shortage, show store/SKU, source-defined stock measure/units, actual authorised inventory and demand/requirements inputs, relevant incoming supply separately if supplied, rule-defined evaluation horizon and estimate. Explain that this is a deterministic rule estimate, not observed stockout or predictive ML. Missing/stale/incompatible critical inputs mean insufficient evidence, not a confirmed risk or invented value.

## Alternative stock comparison (CR-003 approved)

From the shortage detail, open the PM-approved UX-009 comparison sub-view. Show permitted as-of transferable quantity and deterministic source/quantity recommendation only under validated customer rules and evidence. Inspect protected donor requirements, constraints, freshness and rationale; unknown if unverified, recheck before action. No reservation or source write. [UX-009](ALTERNATIVE_STOCK_COMPARISON_PROPOSAL.md). PRD v1.3 is current.

## Stock replacement detail (separate operational update)

| Field | Display only when authorised and supplied |
|---|---|
| Replacement reference | Existing transfer/replacement ID and relevant linked record |
| Product | SKU and description if available |
| Source location | Warehouse or alternative store |
| Destination | Store |
| Requested quantity | Original requested quantity and units |
| Received quantity | Verified actual received quantity and units |
| Receipt | Actual destination receipt timestamp, source record/reference, freshness/availability |
| Status | Confirmed complete under approved rule, partial receipt, or unconfirmed/unknown |

Carrier-reported delivery is not by itself proof of stock receipt. No manufactured quantity or proof-of-delivery link. Distinct from risk alert: a successful receipt does not automatically close the underlying shortage investigation, confirm current stock levels, or imply avoided loss. Human reviews evidence and follows existing operational process.

## Review criteria

- Users can verify rule inputs, estimate and horizon without mistaking them for actual observed stockout.
- Users can distinguish a complete stock delivery from partial or unconfirmed receipt and inspect source evidence.
- Confirmed success requires customer-approved destination receipt and quantity semantics; no unsupported confirmation or autonomous action.
- Links, record values and notifications remain tenant/role scoped; missing fields remain unknown.

PM layout direction approved. Exact customer source contracts, event linkage, rules and permission policy TBD. [Screen 6 administration/source health](SCREEN_06_REVIEW.md) has PM design-direction approval. No overall design sign-off or implementation approval.
