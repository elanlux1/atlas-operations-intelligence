# Competitive benchmark: Atlas Operations Intelligence

Date: 2026-12-22 | Status: research complete; recommendations proposed for PM review. Atlas is a fictional, unimplemented portfolio design. Competitors are real companies, not simulated customers. No new operational data or fabricated customer evidence used.

## Scope and method

Compare the existing [PRD v1.2](../prd/PRD.md) and [UX designs](../../project_workspace/08_Product_Design_and_Workflows/) against publicly available official product pages and developer references for project44, FourKites and Shippeo (direct transportation visibility/control-tower competitors), and Blue Yonder (adjacent retail inventory/fulfillment competitor). This is a desk review, not a feature test, demo, performance benchmark, pricing comparison or customer validation. Public descriptions establish what is advertised/documented, not availability in every subscription, actual quality or complete functionality. Not found means not confirmed in reviewed sources, never proven absent.

## Competitor comparison

| Competitor | Confirmed public capabilities that overlap Atlas | Advertised/documented capabilities beyond current Atlas design | Potential Atlas differentiation to validate (not exclusivity) |
|---|---|---|---|
| project44 Movement | Shipment and SKU-level visibility, data quality diagnostics, exception and case investigation [1–3] | Native predictive ETAs, AI-led bookings/reroutes and automated case creation, case/carrier performance analytics [1–3] | FR-003–007: emphasize original TMS/WMS/carrier/store evidence side by side, distinct exception episodes, field/event-specific authority with inspectable reasons and explicit unknown state rather than a single resolved status. Exact comparable workflow not established by reviewed sources. |
| FourKites | Shipment/order/warehouse visibility, inventory forecasts and WMS current-inventory snapshots; documents a WMS authority for current inventory [4–7] | Seven-day stockout/value forecasts with OTIF impact; inventory projections, recommendations for transfers, alternate fulfillment and expediting; yard/appointment capabilities, data extracts and webhooks [4–7] | FR-006/007/010/011: deterministic, customer-defined store/SKU shortage, field-level contradiction investigation and a separate verified replacement receipt notification with requested vs received quantities. Public evidence does not establish exact equivalent workflow; FourKites already overlaps strongly in inventory and authority. |
| Shippeo | Multimodal/SKU shipment search and tracking, source/connection quality monitoring, delivery evidence [8–10] | Predictive ETAs, map, saved views/widgets, ePOD capture (signatures/photos/comments), carrier onboarding and management [8–10] | FR-002–007/011: linked inventory and ticket investigation beyond transport tracking, explicit field-by-field source conflict, authority and receipt-completeness logic. Shippeo already emphasizes data quality and proof of delivery; no claim that these are unique to Atlas. |
| Blue Yonder | Store, warehouse and network inventory availability, stockout signals and inventory confidence [11–12] | Real-time available-to-sell/available-to-promise calculations, ML safety stock and stockout prediction, reservations, fulfillment sourcing and rebalancing [11–12] | FR-004–007/009/011: evidence-first read-only investigation spanning transport, inventory and tickets, with visible uncertainty, citations if AI is enabled, and actual destination receipt verification. No equivalent exact investigation workflow confirmed in reviewed materials. |

## Capability-level view

D = designed in Atlas, not built; P = publicly documented related capability (not guaranteed identical); U = exact capability unconfirmed from reviewed sources; N = deliberately not included in Atlas MVP.

| Capability | Atlas | project44 | FourKites | Shippeo | Blue Yonder |
|---|---|---|---|---|---|
| Shipment/order visibility | D | P | P | P | P (order tracking) |
| SKU/location stock visibility | D | P (SKU inventory visibility) | P | P (SKU shipment status; store stock unconfirmed) | P |
| Risk / estimated shortage | D (rule-based) | P (in-transit disruption) | P (stockout prediction) | P (delivery risk; store stockout unconfirmed) | P (stockout prediction) |
| Source health / data quality | D | P | P (tracking quality/validation) | P | P (inventory confidence; connector health unconfirmed) |
| Original contradictory facts, source references, timestamps and preferred source reason/version in a single discrepancy-first investigation | D | U | U (WMS authority concept overlaps) | U | U |
| Separate complete/partial/unconfirmed store replenishment notification verified by destination receipt and matching quantities, including alternative-store origin | D | U | U | U (ePOD overlaps, no exact equivalence established) | U (fulfillment/receipt overlap) |
| Optional factual AI synthesis with inspectable material-claim citations and no unsupported conclusion | D (Should; FR-009 conditional) | U | U | U | U |
| Proprietary predictive ETA | N (display source ETA only) | P | P | P | U (autonomous delivery dates not identical) |
| Autonomous operational action / routing / replenishment | N | P | P | U | P |
| Dock/yard scheduling | N | P [13] | P | U | U |
| Saved views, network analytics, capture of proof of delivery | N for full advanced capability; evidence inspection is D | P (case/carrier analytics) | P (analytics/docs) | P (saved views/ePOD) | U (exact combined features) |

## Product positioning hypothesis

Atlas is a read-only evidence-based investigation layer for logistics and retail operations teams that already work across multiple systems. It should help an operator understand what happened, where the information came from, what conflicts, and what cannot yet be verified before the operator acts through existing customer systems. A successful stock transfer notification should require actual destination receipt and matching quantities under an approved rule, not just carrier delivery status. This is a focused workflow, not a claim that competitors cannot do it or that Atlas already outperforms them.

## Recommendations, not approved changes

| Priority | Proposal | Rationale and gate |
|---|---|---|
| P0, retain existing scope | Make discrepancy-first evidence comparison and inspectable source authority central in UX reviews (FR-004–007). | Demonstrate original facts, timestamps, rules and unknowns using existing admissible records only. Validate operator task completion and interpretation against current workflows. |
| P0, retain existing scope | Make replacement receipts easy to inspect (FR-011), including source links/proof where already supplied, and distinguish partial and unconfirmed receipts. | Avoid incorrectly claiming success based on carrier status. Confirm quantity and linkage rules with customer. Capturing signatures/photos is new scope and not approved. |
| P1, technical discovery/possible UX change | Compare existing authorised stock at alternative stores/warehouses from shortage detail, via FR-002 search; assess a dedicated contextual comparison view. | Helps identify where to investigate replacement opportunities. No recommendation of transferable stock based on stale/on-hand-only data, no transfers executed. Dedicated ranking/comparison would need PM change review and actual customer stock availability/eligibility definitions. |
| P1, post-MVP candidate | Saved filters/views and saved investigation context. | Competitor search efficiency suggests potential value. Validate repeated tasks, access revocation, retention and scope before adding; saved progress was not approved. |
| P1, post-MVP candidate | Source completeness/freshness trend scorecard and case workload metrics. | Competitors provide quality or case performance measures. Define eligible records, required fields and denominators before aggregation; no invented metrics or claims. |
| P2, assess later | Financial impact of exposures, stock shortages and proposed interventions. | FourKites markets stockout value forecasts. Meridian cost analysis motivates it, but only customer-verified costs, demand and intervention evidence can support estimates. No synthetic data, unsupported recovered costs or ROI. |
| Defer | Predictive ETA/stockout ML, automated re-routing, replenishment, ticket closure, full yard or transport execution, native ePOD capture and automated procurement. | These are expensive or operationally consequential expansions; retain existing source-provided ETAs and source evidence, deterministic rules and human control. Separate discovery, validation and change approval required. |

## Validation questions

1. Ask relevant users whether the discrepancy-first and evidence-reference workflow solves problems not handled by current tools; measure active investigation time and ability to distinguish unresolved facts with existing records.
2. In vendor demos, request side-by-side conflicting TMS/WMS/carrier observations, customer-defined field-specific authority and version traceability, missing/stale conditions, and verified partial/complete store transfers from warehouse and another store. Check whether their equivalent workflow exists, what SKUs/location metadata is available and what subscription is required.
3. Test whether the optional AI summary can expose authorised evidence for every material claim and withhold unsupported conclusions. Do not equate public AI marketing with tested grounding.
4. Ask engineering about data contracts and availability, identity, security, cost/effort, and feasibility of a read-only integration before estimating delivery.
5. Seek PM review before any new UX or PRD scope. Historical benchmark compared PRD v1.2; PM subsequently approved CR-003 in PRD v1.3 on 2026-12-22 (contextual comparison and evidence-backed transferable quantity/source recommendation). PM also approved CR-004 (private saved investigation progress, Should) in PRD v1.4 on 2026-12-22; saved search/filter and other roadmap candidates remain unapproved. No implementation, deployment or local VS Code access authorised.

## Source register (official sites, accessed 2026-12-22)

1. project44, [Supply Chain Visibility](https://www.project44.com/platform/visibility/).
2. project44, [Decision Intelligence Platform](https://www.project44.com/platform/).
3. project44, [Last Mile Resolution and Insights](https://www.project44.com/platform/ecommerce/last-mile-resolution-and-insights/).
4. FourKites, [Inventory Visibility API](https://docs.fourkites.com/fourkites-api-reference/inventory-visibility).
5. FourKites, [WMS Current Inventory API](https://docs.fourkites.com/fourkites-api-reference/wms-current-inventory).
6. FourKites, [API Reference](https://docs.fourkites.com/fourkites-api-reference) (tracking, inventory, order lifecycle, appointments, webhooks, analytics; licensed add-ons).
7. FourKites, [Inventory Twin and execution intelligence](https://www.fourkites.com/blogs/procurement-inventory-gap-execution-intelligence/) (vendor blog; proposed recommendations/automation, no independent performance claim).
8. Shippeo, [Real-time multimodal tracking](https://www.shippeo.com/platform/multimodal-visibility).
9. Shippeo, [Network Center](https://www.shippeo.com/network-center).
10. Shippeo, [Electronic proof of delivery](https://www.shippeo.com/platform/epods).
11. Blue Yonder, [Inventory Availability](https://blueyonder.com/solutions/order-management-and-commerce/inventory-availability).
12. Blue Yonder, [Order Management capabilities](https://info.blueyonder.com/order-management-commerce/what-capabilities-are-included-in-blue-yonder-order-management).
13. project44, [Decision Intelligence product families](https://www.project44.com/?trk=public_profile__posts-text).

No competitor benchmark establishes exclusivity or superiority. Product positioning and roadmap candidates are hypotheses, not a commitment or customer findings.
