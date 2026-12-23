# Technical discovery plan (TD-001)

Date: 2026-12-22. Proposed for PM review. Atlas is a fictional portfolio simulation. Baseline: PRD v1.4; UX direction D-24; navigation D-23; risk register PX-001; local setup D-25. This is a feasibility plan, not an architecture selection, delivery commitment, source-system connection or build authorisation.

## Objective

Translate approved product requirements into an implementable, evidence-first architecture and ordered backlog. Distinguish demonstrable functions on the existing discovery files from those requiring genuine customer data, approved rules, identity or source integrations. Protect original data; do not generate or backfill operational records; do not treat prior supplemental scenarios as evidence.

## Candidate architecture for evaluation

Prefer assessing a modular monolith first: one web frontend, one modular backend/API, relational read model and isolated evidence ingestion worker. Consider React/TypeScript for frontend, Python/FastAPI for API and deterministic rules, PostgreSQL for relational data and Docker Compose for repeatable local development. Compare against a unified TypeScript implementation and a simpler file-backed read-only prototype. Evaluate setup on Windows, dependency/hosting cost, data lineage, tenant isolation, tests, performance, maintainability and future connector scaling before selecting. No technology is approved. No paid service or model access assumed.

Flow: authorised existing files or approved read-only source contracts → immutable source evidence and validation → tenant-scoped canonical read model and versioned rules → permission-checked API → Search / Investigations / Alerts (six contextual views with entitled Administration). Optional grounded AI is isolated behind evidence and authorisation gates; manual and deterministic functions work without it. Optional private saved drafts use separate Atlas-owned state only. No write-back or execution.

## Work packages

| Order | Work package / proposed simulated owner | Output / completion gate |
|---|---|---|
| 1 | James Carter: data and integrations | Inventory admissible existing datasets, schema and keys, record completeness/lineage, source and field/event mapping, connector feasibility. Document gaps in TMS, WMS, carrier, tickets, SKU/location, demand, stock, donor obligations and verified receipt. Request missing customer inputs; no synthetic substitutes. |
| 2 | James: architecture and stack | Compare candidate architectures, API/data boundaries, tenant scope, ingestion failure, pagination, freshness/invalidation, async workloads and deployment choices. Produce architecture decision record, dependency list, costs and Windows setup prerequisites for review. |
| 3 | James + David Wilson: reliability and security | Map FR-004–007/012 and NFRs: provenance, stale/missing/incompatible states, approved versioned authority rules, identity, default-deny RBAC, tenant isolation, audit, retention, secrets, encryption, revocation, resilience and rollback. Threat model and negative-test plan. |
| 4 | James + inventory/transport owners: alerts and transferability | Evaluate FR-010/011 data and rules, shortage estimate horizon, donor protection and transfer caps, eligibility/arrival constraints, verified destination receipt and deduplication. No approval or available input means not evaluated / unknown, not zero or success. |
| 5 | Priya Sharma: AI feasibility | Compare deterministic summary vs optional FR-008/009 AI with authorised retrieval, verifiable claims and citations, uncertainty handling, injection resistance and fallback; model/vendor/cost decisions pending. |
| 6 | Emily Rodriguez + PM + QA: UX and requirements trace | Align six views and three entry points with existing wireframes. Map each FR/NFR to component, dependency, acceptance test and evaluation measure; PX-001 instrumentation plan without invented data or outcome claims. |
| 7 | James + PM + sponsor: delivery decision | Prioritise Must requirements before Should (AI, saved drafts, email); split local portfolio demonstration from future real integrations. Estimate effort after feasibility, allocate roles, identify release risks, agree implementation scope and review architecture/security/backlog. Separate deployment decision. |

## Development sequence proposed after implementation approval

1. Repository scaffold, developer setup and automated checks; locked dependencies and safe local configuration.
2. Existing admissible evidence ingestion and read-only search with access controls; relation validation and explicit missing/stale/unknown states.
3. Investigation workspace, TMS/WMS/carrier source comparison, SKU/location stock search, provenance and rule-evaluated discrepancies.
4. Alerts, shortage and transfer comparison/recommendation, receipt evidence, with qualification gates; administration read-only.
5. Optional AI summary and private drafts only if approved and feasible; no AI action or source-system write.
6. Acceptance, security, performance/accessibility evaluation, trace logs and controlled demonstration deployment only if separately authorised.

## Definition of discovery done

- Admissible source inventory and feasibility/gaps register, no fabricated inputs.
- Architecture option comparison and proposed ADR, data/API model and source adapter contracts.
- Security and AI evaluation plan; mandatory FR/NFR-to-test trace, risk/dependency register, estimated backlog.
- PM/engineering/security review and implementation decision; separate hosting approval, no claimed production readiness.

## Local coordination

PM supplied terminal output showing standalone Atlas remote, clean local main and HEAD `dee3538`, matching upstream at verification. Actual cloud conversation cannot directly operate the Windows IDE. Use the user's local VS Code Codex session as the local execution surface; synchronise using GitHub, verify working tree before changing branches or fast-forwarding. Do not touch the parent portfolio or other projects. No local file writes performed during verification; no operational datasets or PRD versions to change.


**2026-12-23 update (D-27):** following TD-002, PM approved ADR-001 candidate A, BL-001 backlog and bounded local demonstration development. This historical discovery plan records the prior proposed state; see [local handoff](LOCAL_IMPLEMENTATION_HANDOFF.md) for executable first task. Local tooling, engineering/security validation, customer contracts, funding and deployment remain separate gates.
