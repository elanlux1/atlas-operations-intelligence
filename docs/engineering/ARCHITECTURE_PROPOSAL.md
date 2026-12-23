# ADR-001 (PM-approved for bounded local demonstration): Evidence-first modular architecture

Date: 2026-12-23 | PRD v1.4 | Status: D-27 PM-approved candidate A and bounded local demonstration development; engineering preflight, security review and customer-source validation pending. See [source feasibility audit](SOURCE_FEASIBILITY_AUDIT.md). Fictional portfolio project; no live customer connectors, deployed service, confirmed cost or security certification.

## Decision options

| Candidate | Advantages for Atlas | Drawbacks / risks | Assessment |
|---|---|---|---|
| A: React + TypeScript web; Python + FastAPI modular API; PostgreSQL; local Compose configuration | Separation of UI and evidence/rules; relational links, testable deterministic Python, reusable source adapter, room for independent worker later | Multiple runtimes, migrations/DB operations, local Docker prerequisite, identity and deployment setup | Recommended for evaluation; balances near-term demo and enterprise architecture |
| B: Full-stack TypeScript modular application and relational database | Single language/toolchain and potentially simpler developer workflow | Separate work to reuse Python analysis and design async ingestion/rules; identity and database work remain | Viable fallback if local Python/Compose setup or team capacity fails |
| C: Read-only CSV-backed web demo | Quick historical demonstration with minimal setup | Weak fit for concurrency, scoped search, durable import lineage, refresh and future connectors; may need rework | Time-boxed fallback only, no claim of full MVP |
| D: Separate microservices / streaming platform upfront | Independent future scale boundaries | Higher deployment, network, operational and integration complexity before validated load or real sources | Defer; no demonstrated need today |

D-27 selects candidate A as a modular monolith for bounded local development, pending local tooling and security gates; not a distributed microservices project. Use versioned API contracts, deterministic rule modules and a bounded ingestion/evaluation worker from the same codebase. No Kafka, vector database, managed vendor, paid AI or live connector assumed. Determine exact versions, dependency licensing, local runtime compatibility, DB deployment, auth provider, cost and sizing via local preflight and review; no package installation or deployment executed this turn. Fast local workflow and existing Python analysis motivated recommendation, not external benchmark claims.

## Logical architecture

```mermaid
flowchart TD
  S[Admissible historical CSVs / future approved read-only adapters] --> V[Validate and retain immutable evidence + import manifest]
  V --> D[PostgreSQL tenant-scoped canonical read model and references]
  V --> Q[Quality/gap register]
  Q --> D
  D --> R[Deterministic versioned policy evaluation]
  R --> D
  I[Approved identity / entitlement policy] --> A[API: authenticate and enforce tenant role location]
  D --> A
  A --> U[Web: Search / Investigations / Alerts + contextual details]
  A --> H[Role-scoped read-only Administration]
  A -. optional only after evaluation .-> L[Grounded AI summary / validated citations]
  L -. permission recheck and handoff .-> A
```

Local first: frontend, modular backend and DB; adapter/job code in backend, bounded worker only when needed. One entry point for UI/API, no external listener unless specifically approved. Separate source data from Atlas metadata. Optional AI may not bypass API access; any AI connection uses only authorisation-checked evidence after policy review. Optional private saved progress uses separate Atlas-owned table, never writes customer tickets. AI off and drafts/email disabled by default until gates met.

## Proposed logical contracts (not actual source schema)

| Entity / module | Grain and key design | Guardrail |
|---|---|---|
| import_manifest / source_record | Dataset version and SHA-256, pinned blob/file, source namespace, row ID/ordinal, raw values, actual imported-at, declared source event/snapshot time | Immutable bytes + stable references; imported-at not source event time; explicit unknown source timestamp/authority; preserve original ID/raw values |
| shipment / exception_episode / ticket / activity / status/reopen event | Tenant-scoped source IDs and nullable validated foreign key references, separate raw broken IDs and link state | Keep one exception per distinct episode, no heuristic reparenting; mismatches stay flagged and excluded from confirmed joins |
| stock_observation / shortage_case | Tenant, SKU/location, quantity type, units, timestamp, source record refs, case context | Do not merge system vs physical quantities; historical snapshots not current stock. No invented location or source events |
| evidence_link / data_quality_issue | Scoped subject and linked source record + validity/status | Record issue type, unresolved/confirmed state; no restricted existence leakage |
| policy_definition / policy_evaluation | Approved versioned field/event/shortage/transfer/receipt policy and evidence IDs, evaluated-at, applicability and outcome | No rule/insufficient or stale input => unknown/not evaluated; evaluated no-match separate; never infer or impute |
| alert / receipt_notification | Evidence-backed rule/run or verified replacement identity, permitted recipients and dedup scope | No generation until approved rules and critical inputs; no original record writes; never infer completion or closure |
| optional draft | Atlas-only owner/tenant, minimal permitted linked references/view/check/version/last-saved, authorised notes only | No copied source payloads, notes unverified; re-authorise and refresh; concurrency/expiry protections |
| audit/telemetry | Allowed actor/tenant/action/type/time, bounded pseudonymous correlation and result, timing/failure metadata | No secrets or raw sensitive payloads; access/retention policy before production; no invented trace events |

Tenant namespace derived from approved source manifest and authenticated context, not user-supplied query parameter; fictional customer namespaces only for demo. Indexes proposed on tenant + exact identifiers, scoped relationship joins, SKU/location snapshot and approved alert filters. Retain source units and timestamps as supplied; normalise only with documented mapping. No arbitrary inferred source authority.

## API boundary proposal

| Route (read-only GET unless stated) | Purpose |
|---|---|
| /api/v1/search?type=&id=&location= | Exact accessible shipment/exception/ticket/SKU/location matches, bounded pagination, safe no-accessible-match |
| /api/v1/investigations/{type}/{id} | Linked evidence, episode/role scope, provenance/gaps; no official ticket state writes |
| /api/v1/evidence/{id} and /api/v1/investigations/{type}/{id}/comparison | Raw permitted source references and comparable facts/rule state; unknown vs discrepancy |
| /api/v1/alerts and /api/v1/alerts/{id} | Evidence and evaluation state, risk vs replacement receipt, no false all-clear |
| /api/v1/stock-comparison?context= | Authorised historical stock by typed measure, transferability/recommendation only with approved verified policy |
| /api/v1/admin/source-health | Read-only source/import health, freshness, scoped redacted diagnostics and authorised policy/audit context |
| Optional POST /api/v1/summaries | Request grounded summary only after AI gate; no operational action |
| Optional Atlas-only draft CRUD | Separate future Should feature, policy/owner/version protected; never source-system write |

All routes enforce authenticated server-side scope, verify each record/link before retrieval, generic denied/missing response where needed to prevent existence disclosure; no source write endpoints. Exact API schema/error semantics, migration model and identity policy for review. Ingest is an operator-controlled internal job from allowlist, not a public upload endpoint.

## Security and reliability review proposal (David)

| Risk | Required controls and acceptance direction |
|---|---|
| Cross-tenant/role/location leakage | Default deny; derive approved scope from authenticated identity; scoped DB query and defensive isolation, least privilege and no public raw CSV endpoint. Test search, direct detail, linked evidence, alerts, AI, cache, errors and admin using two existing customer namespaces; no invented operations. Denied/missing indistinguishable as required. |
| Identity/session and secrets | Choose approved identity/auth mechanism (OIDC candidate for production), expire/revoke sessions, no shared production accounts; local app access restricted; no hardcoded tokens, credentials or sensitive logs. Actual local authentication design/roles must be approved and tested. |
| Stale/contradictory inputs / unsafe recommendations | Distinguish reported event vs retrieval, historical vs live source, unknown vs zero, missing vs connector unavailable. Authority/rule versions approved before evaluation; critical input changes invalidate suggestions. Store reason/provenance; no automated action. |
| Source integrity / recovery | Immutable archive and hash/manifests, idempotent imports and separate quality flags, no mutation or invented repair. Test interrupted/repeated import, backup, restore and rollback; RPO/RTO targets provisional. |
| Optional model leakage / hallucination / injection | Treat retrieved source text as untrusted; minimise authorized retrieval; no automated operations/tools; validate each material fact and citation, re-check access on display, abstain on unknown, deterministic/manual fallback. No external model request until approved privacy, security, budget and evaluation. |
| Private draft risk | Defer. If enabled, minimise Atlas-only state, owner/tenant/location auth on every action, notes clearly unverified, retention/deletion, version conflict and refresh on resume. |
| Observability / capacity | Bounded pagination, queries/timeouts, async evaluation only as needed, permission-scoped audit, no sensitive log details or fabricated telemetry. Instrument PX-001 active time vs waiting boundaries, task transitions, evidence/alert errors and source health; set alerts/runbooks and test workload after agreed profile. |

No security certification, production access or actual test execution implied. Production data residency, encryption/key management, retention/deletion, customer identity/access contracts and infrastructure change approval remain gates. Numeric latency, availability and restore targets from PRD are proposed, not SLA commitments; evaluate once workload/deployment known.

## AI evaluation (Priya)

Compare deterministic evidence panel/summarisation (default) to an optional model-assisted summary, using only existing admissible records and permission-approved test tasks. Candidate model choice, provider, data handling, cost and integration are open. Curate eligible existing cases covering missing values, 3 broken links, conflicting evidence and historic stock; define expected evidence fact references from raw data. Reviewer checks factual support, citations, uncertainty, time/cost and unauthorised disclosure; do not generate supporting operational evidence or test populations. Use actual security test actions (attempt forbidden access or instruction-like text as test-only inputs, not invented customer facts). PRD evaluation gates: 100% material factual evidence coverage, zero unsupported material facts and zero unauthorised disclosure on evaluated set; report sample coverage and limitations, not a universal guarantee. Model failure/time-out must leave mandatory workflow available. FR-008 Should and FR-009 mandatory if AI enabled. No API credentials, model evaluation or vendor commitment yet.

## Recommendation and gate

D-27: PM approved candidate A for a bounded historical demonstration and [backlog and acceptance plan](DEVELOPMENT_BACKLOG.md). Begin via [local implementation handoff](LOCAL_IMPLEMENTATION_HANDOFF.md), validating local tooling and security gates. Retain scope of all 12 FRs and 30 NFRs; visibly mark blocked live-data/approved-rule functions not evaluated. This does not authorise lowering an MVP Must requirement, live source integration, customer/public deployment, spending or claiming fully functioning production alerts/transfer recommendations. PM scope/architecture sign-off recorded; engineering/security verification and external validation remain pending. User validation and customer contracts cannot be simulated as actual approval.
