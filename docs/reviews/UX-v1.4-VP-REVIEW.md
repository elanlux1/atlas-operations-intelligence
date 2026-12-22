# VP Product review: UX design direction against PRD v1.4

Date: 2026-12-22 | Decision D-24 | Awunti Elan (PM, explicit in-chat overall sign-off) | Sarah Mitchell (simulated VP Product review). Atlas is a fictional portfolio project. This is a document/design review, not independent customer validation, tested usability, technical verification, funding or deployment approval.

**Decision:** Overall six functional views and D-23 three-entry navigation approved for architecture and technical discovery only; PM approval recorded, simulated VP gives conditional design-direction sign-off. PRD v1.4 unchanged, five MVP capabilities, 12 FRs and 30 NFRs retained. Core requirements Must; FR-008 AI summary and CR-004 private saved progress Should (FR-009 mandatory if AI enabled), email Should per FR-011 subject to policy. No real user tests, connector tests, security tests or live metrics executed. No automatic transfer or source-system write; no generated operational data.

## Verification against requirements

Reviewed canonical PRD v1.4, UX-001/002/003, integrated UX design review and PX-001 risk register.

| Screen / design item | Requirements / check | VP document-review finding |
|---|---|---|
| 1 Search | FR-001–003, 004–005, 012 | Pass at design level: separate record types, SKU and store/warehouse lookup, accessible-only results and safe empty state; visible stock measure/units/provenance/freshness clarified in wireframe. |
| 2 Investigation workspace | FR-003–009, 012 | Pass at design level: linked episodes, TMS plan, WMS and carrier tracking evidence, timestamp/freshness and source state, discrepancies, all evidence/timeline. Optional AI links/unknowns and manual fallback retained. Private drafts Should, minimal references and current access/evidence on resume. Entry-aware return path clarified. |
| 3 Evidence comparison | FR-004–007, 009, 012 | Pass at design level: discrepancy-first, full source comparison available, distinguish genuinely comparable vs missing/stale/incompatible, versioned authority rule or unresolved, preserve raw facts. Actual customer policies TBD. |
| 4 Alerts and operational updates | FR-010–012 | Pass at design level: separate risk and replacement updates, severity vs confidence, deduplication policy, evidence-linked. Distinct not-evaluated/empty/limited states clarified. No false all-clear, no invented counts. |
| 5 Alert detail / transfer recommendation / receipt | FR-002/003/004–007/010–012 | Pass at design level: source-based shortage rule and horizon; comparison, as-of transferability and recommendation, donor protection and eligibility; confirmed receipt requires destination evidence and quantity, partial/unconfirmed clear; no automatic operational action. Rule feasibility, source access, and update/refresh timing not established. |
| 6 Administration | FR-001/004/005/007/012; NFR-011–019/024/027 | Pass at design level: connection state vs freshness, scoped rule/audit/access context and redacted errors; no credentials/config edits or unauthorised existence. Server-side access/retention to be designed/tested. |
| Navigation and user goals | D-23, FR-002/003/012, NFR-025/026 | Pass at design level: Search, Investigations, Alerts; contextual details and separate entitled Administration. Six functional views are not six mandatory steps. Performance, accessibility and task completion remain untested. |
| Risk/evaluation | PX-001, NFR-027/028, PRD-007 | Pass plan coverage: goals, high-impact risks, metric/evidence boundaries, owners, proposed trace fields and future review cadence. No telemetry or measured outcomes; provisional targets and evidence coverage need customer/engineering/security agreement. |

## Non-scope wireframe corrections

1. Screen 1: make stock result measure/units, source and freshness visible rather than only described in surrounding prose.
2. Screen 2: return to originating search, alert or My investigations context instead of always back to search; safe state if scope/access changed.
3. Screen 4: distinguish not evaluated/limited coverage, no accessible alerts and actual evaluated no-match within permitted scope. Separate receipt-update columns from risk severity/confidence.
4. Clarify that FR-011 email is Should (not a committed channel/workflow), not a newly added capability.

These clarify existing approved PRD and D-23, not feature additions. Detailed visual design and representative user testing remain open.

## Handover conditions and next owners

| Gate | Owner in simulation | Required evidence before delivery decision |
|---|---|---|
| Customer integration and evidence feasibility | James Carter + customer source owners | Verified source contracts and allowed read-only access for TMS, WMS, carrier, inventory/demand, tickets, receipt/transfer and identity; mapping, relationships and timestamp semantics. Missing data requested, never invented. |
| Deterministic shortage/transfer and authority policy | James + customer inventory/transport owners | Real compatible quantity/demand/commitments/safety stock/movement inputs; authority, freshness, transfer eligibility/capacity, priority/quantity, timeline and receipt rules approved. Withhold recommendations when unverified. |
| Architecture and scalability | James Carter | Compare architecture options, capacity/latency boundaries, connector failures, async/bounded retrieval, pagination, freshness/invalidation and safe observability; technical risk/dependency and delivery estimate. No final stack selected. |
| AI and security | Priya Sharma / David Wilson | Evaluate optional AI grounding vs deterministic/manual workflow, access/tenant isolation incl draft owner, notes/retention, revocation, redaction, audit, fault/recovery, threat model and test plan. |
| UX validation and business evaluation | Emily / PM / customer ops | Representative tasks using admissible data, accessibility, completion, navigation, active vs waiting time, manual contacts and eligible adoption; PX-001 goals/metrics baseline/denominator and approved thresholds. No measured improvement asserted. |
| Build and pilot gate | PM / Daniel Brooks / Engineering | Architecture/feasibility and backlog reviewed, funding/schedule, privacy/customer permissions and acceptance plan reviewed. Explicit PM permission for local VS Code and implementation, separate deployment approval. |

**VP recommendation:** Progress to technical discovery; preserve scope and risk register. Prioritise deterministic read-only evidence and critical reliability/security over optional AI, saved drafts and additional channel features if constraints prevent readiness. Changes to scope require PM decision. No customer/user, engineering, security, investment or launch sign-off inferred.
