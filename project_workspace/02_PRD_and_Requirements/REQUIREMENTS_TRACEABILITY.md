# Requirements traceability (PRD v1.1 design baseline)

Replaces the candidate FR-01–FR-10 traceability from discovery. Detailed stories, rules and acceptance criteria are in [the canonical PRD](../../docs/prd/PRD.md). New three-digit IDs distinguish the current scope. PM approval for design/discovery on 2026-12-21; technical implementation readiness pending.

| PRD ID | MVP | Discovery problem / evidence | Validation or measurement |
|---|---|---|---|
| FR-001 | 01 | Fragmented TMS/WMS/carrier records reported by Northstar; Meridian fragmented inventory and tracking | Connector authorisation, evidence integrity |
| FR-002 | 01 | Manual lookup, inconsistent links; Meridian inventory/stock visibility and Inventory Planner need (CR-001) | Shipment/exception/ticket ID and SKU/location search; correct authorised results, stock provenance, no inferred quantity; lookup active time |
| FR-003 | 01 | Separate operational systems, multiple exception episodes, SKU/location inventory evidence | Link accuracy and workspace task completion; no inferred shipment/exception relationship |
| FR-004 | 02 | Delayed updates and uncertain status | Provenance/freshness display and audit |
| FR-005 | 02 | Missing signals and incomplete links | Missing vs stale vs unavailable tests |
| FR-006 | 03 | Conflicting system evidence | Rule precision/recall against adjudicated cases |
| FR-007 | 02/03 | Field-specific authoritative sources | Authority-rule review and conflict tests |
| FR-008 | 04 | Repetitive synthesis and evidence review | AI vs deterministic workflow; quality and latency |
| FR-009 | 04 | Unreliable status/unsupported certainty | Citation integrity and permission checks |
| FR-010 | 05 | Late detection and limited intervention window | Rule quality, time to evaluation and alert lead time |
| FR-011 | 05 | Need timely triage and prioritisation | Alert delivery, recipient permissions and duplicate control |
| FR-012 | All | Enterprise data confidentiality | Negative cross-tenant/access tests |

All links between pain and capability are hypotheses pending pilot measurement. Review evidence, requirement acceptance, dependencies and measurable technical test before declaring ready.
