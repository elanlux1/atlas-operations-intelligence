# Requirements traceability (PRD v1.4 design baseline)

Replaces the candidate FR-01–FR-10 traceability from discovery. Detailed stories, rules and acceptance criteria are in [the canonical PRD](../../docs/prd/PRD.md). New three-digit IDs distinguish the current scope. PM approval for design/discovery on 2026-12-21; technical implementation readiness pending.

| PRD ID | MVP | Discovery problem / evidence | Validation or measurement |
|---|---|---|---|
| FR-001 | 01 | Fragmented TMS/WMS/carrier records reported by Northstar; Meridian fragmented inventory and tracking | Connector authorisation, evidence integrity |
| FR-002 | 01 | Manual lookup, inconsistent links; Meridian inventory/stock visibility and Inventory Planner need (CR-001/003) | Shipment/exception/ticket ID and SKU/location search; correct authorised results, stock provenance, no inferred quantity; contextual comparison with permissions, distinct measures and lookup active time |
| FR-003 | 01 | Separate operational systems, multiple exception episodes, SKU/location inventory evidence, interrupted investigations and repeat lookup (CR-004 Should) | Link accuracy and workspace task completion; no inferred shipment/exception relationship; shortage context and return path to alert; private saved draft resume/refresh, version conflicts, retention, no source writes (Should) |
| FR-004 | 02 | Delayed updates and uncertain status | Provenance/freshness display and audit |
| FR-005 | 02 | Missing signals and incomplete links | Missing vs stale vs unavailable tests |
| FR-006 | 03 | Conflicting system evidence | Rule precision/recall against adjudicated cases |
| FR-007 | 02/03 | Field-specific authoritative sources | Authority-rule review and conflict tests |
| FR-008 | 04 | Repetitive synthesis and evidence review | AI vs deterministic workflow; quality and latency |
| FR-009 | 04 | Unreliable status/unsupported certainty | Citation integrity and permission checks |
| FR-010 | 05 | Late detection, limited intervention window, store shortage risk and PM-requested reduction in manual stock-manager follow-up (CR-002/003) | Rule quality, explicit store/SKU inputs/horizon, unknown when insufficient evidence; time to evaluation and alert lead time; transferable quantity correctness, donor protection, recommendation policy/units/eligibility/evidence, invalidation, no stock writes; manual calls and active time per eligible investigation |
| FR-011 | 05 | Need timely triage and confirmation of replacement stock receipt (CR-002) | Alert delivery; verify source/destination/SKU/requested vs received quantity and receipt authority, complete vs partial/unknown, duplicate control and permissions |
| FR-012 | All | Enterprise data confidentiality | Negative cross-tenant/access tests; owner-scoped draft and revoke/delete/cache tests when enabled |

All links between pain and capability are hypotheses pending pilot measurement. Review evidence, requirement acceptance, dependencies and measurable technical test before declaring ready.
