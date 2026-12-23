# TD-002: Original source inventory and integration feasibility

Date: 2026-12-23 | Baseline commit `60aec4e7e7b079a4c073abbb9f2008cff1a86209` | PRD v1.4
Status: source-file audit executed; integration and customer-policy validation pending.
All records are fixed fictional discovery inputs. No real customer, live integration, production access, new operational records or measured business outcome.

## Admission and verification

Read the eight full upstream original discovery CSVs at the pinned commit. Parse quoted CSV values and count physical records excluding headers. Check column shape, blank/duplicate primary identifiers, exact nonblank foreign keys and cross-reference consistency; preserve raw values and missing fields. Northstar source owner/90-day observation window (Sep 1–Nov 29 2026 UTC), extraction Nov 30 06:00 UTC, pre-window context, and UTC convention are documented in its data README; Meridian original case observations span Sep–Nov 2026; extraction instant, timezone and live freshness contract not verified. These are repository simulation inputs only. No customer API credentials, actual access/identity policy or signed connector agreement supplied.

| Original file | Rows | Fields | Malformed | Blank PK | Duplicate PK | Upstream Git blob SHA |
|---|---:|---:|---:|---:|---:|---|
| exceptions.csv | 1,865 | 10 | 0 | 0 | 0 | `425f7684f710726dfd812f1c64a11a14be0b63e1` |
| investigation_events.csv | 5,401 | 13 | 0 | 0 | 0 | `a069078ea8c02caee588ff24111c7995ad9cf8a2` |
| reopen_events.csv | 157 | 14 | 0 | 0 | 0 | `23b93e6ae6fb9a55a1c5e25a112db79e6c3fc993` |
| shipments.csv | 43,565 | 10 | 0 | 0 | 0 | `07239a0abe658182133705ac00b675bab7eb49d4` |
| ticket_status_history.csv | 5,957 | 8 | 0 | 0 | 0 | `5ddc13acb63a8528f1ad199522df7e3f450a95da` |
| tickets.csv | 1,169 | 14 | 0 | 0 | 0 | `decbe56bbb6c2d46618bba666fc92a59072ee4d7` |
| proactive_disruption_stock_shortages.csv | 189 | 33 | 0 | 0 | 0 | `cd661f86de2c14b39478b1df235068f480b559c4` |
| reactive_disruption_stock_shortages.csv | 936 | 33 | 0 | 0 | 0 | `6e4987b970d5f5460ba33d5ea043f6e21aa97c65` |

Eight files contain **59,239 records across different grains**, including 58,114 Northstar rows and 1,125 Meridian shortage cases (not a total investigation denominator). Exact upstream file bytes for 3 restored files verified by matching local saved files' Git object hashes with the pinned tree, and SHA-256 with restoration manifest:
- exceptions.csv: 5793755fd864af7932eb263481c7fbb4eb2f35dd9551b81f14e1f8357fd7e515
- proactive_disruption_stock_shortages.csv: 19c7ae2b1018ea0c9bdc3de7e73092038aeedc7f4444a728e5cb9bc50b794b32
- reactive_disruption_stock_shortages.csv: 7e577fbfdebf9d5e3de550c468db43d88f9d9d0d3d2c021bac5c7e6b5ebfdcb5

Other five file profiles use full content returned by GitHub at recorded blob IDs; SHA-256 to be computed from actual downloaded bytes during local import. Scope: shape, keys, selected relationships and missingness, not a full timestamp or KPI rerun. Source labels do not establish original TMS/WMS/carrier records or verified authority.

## Northstar: relationship validation

| Referencing column | Target | Total | Exact valid | Blank | Broken |
|---|---|---:|---:|---:|---:|
| exceptions.csv.shipment_id | shipments.csv | 1,865 | 1,865 | 0 | 0 |
| tickets.csv.shipment_id | shipments.csv | 1,169 | 1,169 | 0 | 0 |
| investigation_events.csv.shipment_id | shipments.csv | 5,401 | 5,401 | 0 | 0 |
| reopen_events.csv.shipment_id | shipments.csv | 157 | 157 | 0 | 0 |
| tickets.csv.exception_id | exceptions.csv | 1,169 | 1,121 | 45 | 3 |
| investigation_events.csv.exception_id | exceptions.csv | 5,401 | 5,204 | 185 | 12 |
| reopen_events.csv.exception_id | exceptions.csv | 157 | 157 | 0 | 0 |
| ticket_status_history.csv.ticket_id | tickets.csv | 5,957 | 5,957 | 0 | 0 |
| investigation_events.csv.ticket_id | tickets.csv | 5,401 | 5,400 | 0 | 1 |
| reopen_events.csv.ticket_id | tickets.csv | 157 | 157 | 0 | 0 |
| tickets.csv.parent_ticket_id | tickets.csv | 1,169 | 65 | 1104 | 0 |
| exceptions.csv.related_exception_id | exceptions.csv | 1,865 | 17 | 1848 | 0 |

- 1,121 valid ticket-to-exception links have zero ticket/exception shipment mismatches. Preserve 45 blank and 3 broken; candidate links previously identified remain unconfirmed. Broken IDs: EXC-3399915 (4 activity rows), EXC-3399901 (3), EXC-3399908 (5). Do not merge distinct episodes.
- Investigation event INV-2001366 references absent ticket NSD-TCK-10420. Two events INV-2001015 and INV-2002981 have shipment IDs inconsistent with the linked ticket; independently, two activity event shipment IDs disagree with their linked exception. These anomalies are consistent with historic quality notes; exact IDs now verified. Preserve records, flag broken/conflicting links, do not auto-repair, silently assign them to another episode or expose them outside authorised scope.
- 59 initial resolution timestamps missing, 638 shipment customer references blank, 69 exception resolution timestamps blank. Absence of closure or other missing values cannot be imputed; blank parent/previous status can be legitimate.
- 157 raw reopen-event rows, distinct from prior 150 eligible/validated event register. No new reopening calculation or causal inference in this audit.
- Investigation events contain TMS (1,187), WMS (565), Carrier Portal (955), Phone (1,226), Ticketing - Email (632), Email (463), Teams Chat (104), Ticketing (269) activity source labels. Labels and notes are investigation records, not system-native tracking histories, authoritative facts or proof of connector access.

## Meridian: historical stock/shortage evidence

- 189 proactive + 936 reactive, 1,125 unique nonblank case IDs and shipment IDs across both, 179 distinct stores and 636 SKUs; 1,123 distinct store/SKU pairs. Data origin on every row is Synthetic simulation.
- All rows provide inventory snapshot time, system stock, forecast sales per hour, observed pre-shortage sales per hour and ETA fields. Physical count missing for 305; first recorded signal missing for 135.
- Alternative stock count present on 974 rows (317 explicitly zero), missing on 151. Alternative delivery estimate missing on 206. These are historical case-level observations, not current or donor-identified transferable quantities; positive stock is not a recommendation.
- Replacement receipt timestamp present on 653 rows and blank on 472; stock restoration timestamp missing on 10. Timestamp alone cannot establish completed replacement or verified matching quantities. Source label alone cannot establish proof of destination receipt. No donor store/warehouse identifier, transfer ID, requested/received quantity, reservations, safety stock, dispatch constraints or authoritative receipt proof in the original 33-column schema.
- The 1,125 records cover shortage-associated cases only. The reported 3,600 investigations remain an unverified stakeholder estimate; the 2,475 manufactured additions and 194 generated Group A/B scenarios are excluded. Do not generate any extra cases, stock quantities, transactions, demand, events or missing source histories.

## Integration and PRD feasibility

| Domain / feature | Existing admissible evidence | Demo feasibility | Actual customer dependency / gap |
|---|---|---|---|
| Shipment, exception, tickets and activities (FR-001–003) | Six Northstar CSVs, exact links and gaps | Historical search, navigation, evidence timeline; show gaps | Authorised source system access, API/export contracts, stable IDs, event/ingestion timestamps, timezone, update and deletion semantics |
| TMS and carrier tracking / WMS (FR-001/003/004) | Northstar activities/source labels, Meridian ETA and signal fields | Show recorded observations and provenance, NOT live system tracking or arbitrary independent source events | TMS booking/plan/revisions; WMS dispatch/receipt; carrier tracking event IDs, status/location, event time and POD, read-only entitlement |
| Stock lookup (FR-002/003) | Meridian SKU, store, historical system stock, physical count and snapshots | Historical exact SKU/store lookup, distinct raw measures, no current claims; unknown warehouse results | SKU/location master, inventory snapshot/event contract, units, ownership, locations/warehouse IDs, source authority, refresh and scope |
| Reliability and discrepancy (FR-004–007) | Nulls, timestamps, conflicting relationships and historical observations | Actual source-file provenance, gap states and link contradictions; no unsupported cross-system factual conflicts | Comparable field/event facts, authoritative sources, tolerances, approved freshness/versioned mapping, materiality rules |
| Shortage alerts (FR-010/011) | Stock and historical forecast rate + actual shortage case | Historical evidence review; design rule gate, not evaluated/unknown until approved | Approved horizon, demand and supply semantics, stock measure, receipt and freshness policy, thresholds, eligible scope, severity/confidence and deduplication |
| Transfer quantity and recommendation (FR-010 CR-003) | Case-level alternative stock count and estimated delivery time | Display recorded count separately, not available-to-transfer quantity; withhold recommendation | Donor identities, authoritative transferability or contract for stock + non-overlapping obligations, protected demand/safety stock, eligibility, pack/dispatch/arrival rules |
| Replacement success (FR-011) | Historical replacement receipt timestamps | Show recorded timestamp and unconfirmed state; no success/risk-resolution claim | Reliably linked replacement ID, origin/destination, requested/received quantities/units, destination receipt evidence and completion policy |
| Admin and role isolation (FR-012) | Fictional customer namespaces and scope concept only | Design read-only import status + scoped access; no fake connectivity or credentials | Approved IDP, entitlement model, tenant/location role assignments, audit and data retention |
| Optional AI / private drafts | Existing admissible data and PRD conditions | Defer by default; manual workflow works | Model, cost, privacy, citation eval, draft retention/notes and authorisation policy |

## Contract request register (proposed to fictional owners; not sent)

| ID | Owner | Required contract; minimum fields/rules |
|---|---|---|
| GAP-01 | Customer TMS owner | Shipment ID (stable namespace), plan/version, lifecycle event ID, event type/status, event timestamp + timezone, source update/retrieval, link to exception where present |
| GAP-02 | Customer WMS / carrier owners | Shipment/handling unit or tracking ID and verified crosswalk, dispatch/scan/POD/receipt event IDs and evidence; source timestamps, measurement semantics, availability and authentication |
| GAP-03 | Customer ticketing owner | Episode and ticket crosswalk, explicit parent/continuation, history/version, unresolved broken reference confirmation; no inferred repair |
| GAP-04 | Inventory owner | Tenant-authorised SKU/location master, source record ID, on-hand/available/reserved quantity definitions and units, stock snapshot/event timestamp, demand time bucket/horizon, confirmed incoming and actual receipt; rule/version and freshness |
| GAP-05 | Inventory/transport owners | Donor identity, SKU, available-to-transfer quantity or sufficient donor balances/obligations/protected demand, movement eligibility, units/pack and dispatch/arrival constraints; approved policy on caps/prioritisation/dedup/invalidation |
| GAP-06 | Store receiving / transport owners | Replacement/transfer identifier and linkage, actual origin and destination, SKU, requested/received quantity & units, destination receipt event/time and proof, completion/dedup rules |
| GAP-07 | Customer IT, security, source owners | Read-only connection/entitlement, identity claims and roles/location, legal permission, extraction/version/deletion/retention, schema/cursor/backfill/error/rate limit, freshness and timestamp policy, audit/privacy/security review |
| GAP-08 | PM/customer operations | Representative workload/users, alert prioritisation, authority rules, KPI baseline and acceptance thresholds; no live performance assumed |

For actual connections, establish protocol and schema, read-only service principal, source ownership approval and negative test coverage before connecting. No real customer requests sent; outstanding customer data/policy is unavailable in this simulation.

## Import allowlist

The eight files above are the sole initial runtime operational inputs. Derived registers may be reviewed as analytical references, not extra source events. All other CSV/ZIP files (including generated Northstar carrier histories or summaries, Meridian supplemental histories, financial scenarios and manufactured master) excluded from runtime ingestion unless provenance independently establishes admissible original/customer data and PM approval. No directory-wide glob ingestion. Raw source bytes archived unchanged; capture file hash, dataset version, row identifier/lineage, source fields and actual import timestamp, not invented historical ingestion time. Normalisation in separate Atlas read model only; no fabricated joins or values. Provenance rules: [policy](../../project_workspace/00_Project_Governance/DATA_PROVENANCE.md) and [restoration](../../project_workspace/04_Customers/SOURCE_RESTORATION_2026-12-18.md).

Pinned file paths:
- [exceptions.csv](../../project_workspace/04_Customers/Customer_001_Northstar_Distribution/data/exceptions.csv)
- [investigation_events.csv](../../project_workspace/04_Customers/Customer_001_Northstar_Distribution/data/investigation_events.csv)
- [reopen_events.csv](../../project_workspace/04_Customers/Customer_001_Northstar_Distribution/data/reopen_events.csv)
- [shipments.csv](../../project_workspace/04_Customers/Customer_001_Northstar_Distribution/data/shipments.csv)
- [ticket_status_history.csv](../../project_workspace/04_Customers/Customer_001_Northstar_Distribution/data/ticket_status_history.csv)
- [tickets.csv](../../project_workspace/04_Customers/Customer_001_Northstar_Distribution/data/tickets.csv)
- [proactive_disruption_stock_shortages.csv](../../project_workspace/04_Customers/Customer_002_Meridian_Retail_Distribution/data/proactive_disruption_stock_shortages.csv)
- [reactive_disruption_stock_shortages.csv](../../project_workspace/04_Customers/Customer_002_Meridian_Retail_Distribution/data/reactive_disruption_stock_shortages.csv)
