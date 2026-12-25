# PM-approved engineering backlog and acceptance gate (BL-001)

Date: 2026-12-23 | PRD v1.4 | Status: D-27 PM-approved backlog and bounded local historical demonstration; individual task completion, security, customer and deployment gates pending. [Source audit](SOURCE_FEASIBILITY_AUDIT.md) and [ADR-001](ARCHITECTURE_PROPOSAL.md). All stakeholder roles are simulated. No live customer validation or measured delivery outcomes.

## Delivery approach

Build a bounded read-only historical demonstration first, then validate the remaining MVP Must requirements when actual customer source/policy and security dependencies become available. A demonstration that suppresses unsupported recommendations is not a fully validated MVP. Six functional views remain, with Search, Investigations, Alerts as three primary nav entries; scoped Administration separate. No scope reduction or AI substitution for deterministic core. Use a single standalone Atlas checkout in Windows VS Code. Work in a dedicated feature branch (propose feature/atlas-mvp-foundation), review diffs and tests before merge; no parent portfolio modifications. Local access permission verified from PM output but this cloud conversation cannot directly operate the Windows IDE; coordinate local Codex and GitHub, no automatic remote deployment.

Relative sizing: S = small contained task, M = moderate cross-module effort, L = large/integration or multiple validation tasks; estimates are early planning hypotheses, subject to team capacity, tooling and source access. No committed hours/cost/deadline. Near-term sequence prioritises S/M foundations and an end-to-end search/investigation slice; actual delivery date to estimate after preflight. Delay full-MVP claim if gates fail.

| ID | Priority / size | Owner | Deliverable, prerequisites and acceptance gate |
|---|---|---|---|
| ENG-00 | P0 / S | James | Verify correct, clean repo at current upstream; local Windows runtime/tooling, Docker capability, dependency locks/licensing and configuration, no secrets. Confirm selected stack and isolated branch. Establish CI/lint/test commands. D-27 bounded build approval granted; run preflight and respect local tool/system permissions before project dependency setup. |
| ENG-01 | P0 / M | Backend + data | Explicit 8-file allowlist; immutable archive/hash/manifest, canonical read model and idempotent import. Validate against TD-002 counts and record IDs; preserve missing and broken links. Repeated import no duplicates; fail visibly on malformed/interrupted/unauthorised input without mutating sources. FR-001, NFR-023/024. |
| ENG-02 | P0 / L | Backend + security | Auth and tenant/location/role scope, least privilege and redacted audit. Local permitted account setup without fake customer identities; approved test access boundaries using existing Northstar/Meridian datasets. No unauthorised existence/links; all subsequent routes inherit controls. FR-012; gate before accessible data UI. |
| ENG-03 | P0 / M | Frontend + backend | Screen 1 Search: typed exact shipment, ticket, exception, SKU, store/warehouse identifiers; accessible results, distinguish units/data gaps, historical evidence timestamps, bounded pagination and safe empty/denied. FR-002/004/005/012. Depends ENG-01/02. |
| ENG-04 | P0 / L | Frontend + backend | Screens 2/3: discrepancy-first workspace + contextual evidence comparison; provenance, separate episode and source history, actual observed TMS/WMS/carrier activity labels, historical stock values, correct return path, quality issue state. No unsupported independent tracking feed. FR-003–007/012. Depends ENG-01/02/03. |
| ENG-05 | P0 / M | Backend + frontend | Design versioned deterministic policy/evaluation interfaces, not-evaluated/unknown vs evaluated no-match, explicit source/field mapping and unknown authority. Policy-gated, not invented data or policy. Evidence references, freshness semantics and actual link discrepancies. FR-004–007/010, SRC GAP-01–07. Depends ENG-01/02/04. |
| ENG-06 | P0 / M | Frontend + QA | Screens 4/5: alert/evidence review, historical stock comparison, separate receipt status and unsupported recommendation/coverage reasons; show no live alert evaluation with missing customer policy. Do not equate reported alternative stock to transferable stock or timestamp to verified receipt. FR-010/011/012, CR-003. Demo can show gap states, positive outcomes blocked. |
| ENG-07 | P0 / M | Frontend + platform security | Screen 6: read-only permitted data import/source health, actual timestamps and gap counts, scoped audit/redacted errors and policy status; no live connection claim or credential editor. FR-001/004/005/007/012. Depends ENG-01/02. |
| ENG-08 | P0 / L | James + customer TMS/WMS/carrier/IT | Real read-only adapters, source authority, current data freshness and recovery only after authorised contracts, source credentials and access validated. FR-001/004–007. GAP-01–04/07 blocked, not demo acceptance. |
| ENG-09 | P0 / L | Backend + customer inventory/transport owners | Positive deterministic risk/shortage evaluation, separate severity/confidence, dedup and alerts, re-evaluation/invalidation and transferability/quantity recommendation with approved evidence, eligible donor protection, caps. FR-010/011 CR-003; GAP-04/05/07/08 blocked. No automatic actions. |
| ENG-10 | P0 / M | Backend + customer receiving | Positive verified receipt confirmation and dedup, partial/unconfirmed states, exact origin/destination/SKU/requested/received quantity units/time. FR-011; GAP-06/07 blocked. No automatic shortage closure. |
| ENG-11 | P1 / L | Priya + David | Optional AI evaluation and grounded summary, FR-008/009, compare deterministic baseline; gate on authorised data, provider/cost/privacy and evaluation, citations and fallback. Defer by default, do not claim AI active. |
| ENG-12 | P1 / M | Backend + Emily + David | [Private investigation saves across sign-ins](ENG-12.md), FR-003 CR-004. D-40 approves local engineering. Enable only after individual identity, customer retention policy, durable storage, recovery and security checks are verified. |
| ENG-13 | P1 / M | Backend + David | Optional email, FR-011; separate customer routing/privacy consent and failure isolation; defer by default. |
| ENG-14 | P0 / L | QA + engineering | Regression, access denial, source integrity, UI accessibility, usability task script, performance and failure/read-only tests; document actual observed failures/gaps, instrumentation PX-001, release checklist and risk review. No fabricated test outcomes. |
| ENG-19 | P1 / S | Frontend | Hosted visual redesign with public About and Policy pages. Preserve access controls. |
| ENG-20 | P1 / S | Frontend | Keep the base URL until session verification and show a stable role fragment while signed in. |
| ENG-21 | P1 / S | Frontend | Refine the hosted visual design across screen sizes without changing navigation or data access. |
| ENG-22 | Unscheduled / unestimated | Unassigned | **Planning only. Implementation deferred.** Review existing session cookies and audit coverage for all roles. Plan a tenant-scoped, administrator-only view of sign-in successes and failures, sign-outs, expiry and activity timestamps. Use pseudonymous account IDs and verified roles when known. Derive duration only from recorded session boundaries. Keep only an opaque session identifier in the secure session cookie. Never store passwords in cookies or log passwords, cookie values, tokens or request bodies. Before implementation, agree on retention and access rules and define tests for redaction and cross-tenant denial. |
| ENG-18 | P1 / S | Frontend | Add a hosted home directory with icon links and role-aware navigation. |
| ENG-17 | P0 / M | Platform | D-39 isolated Northstar summaries and Calgary shipment lookup on Render. |
| ENG-16 | P0 / M | Platform | D-38 authenticated Render demo with private PostgreSQL, exact HTTPS origin and hosted role checks. |
| ENG-15 | P0 / M | Platform + PM | Controlled local demo handoff and review; approved host/budget/domain/auth scope, separate deployment approval, backup/rollback and runbook. No public live customer access or URL promised before authorisation. |

## Ordered work increments

1. **Foundation**: ENG-00–02: verified environment, specialised agent responsibilities if explicitly approved for implementation, contracts, import and access control. Git review required.
2. **Historical vertical slice**: ENG-03–04 then ENG-05: Search and Investigations with real existing records and source reliability/permission tests. Verify timeline/role scope before more UI.
3. **Portfolio demonstration**: ENG-06/07/14: Alerts and scoped Administration with truthful not-evaluated/unknown states and available historical observations; manual investigation usable. Demonstrate using verified existing IDs. No unapproved positive alerts, AI, transfer or receipt success.
4. **Full MVP validation**: ENG-08–10/14: requires actual source access, source/time semantics and approved policies; positive paths blocked as documented. Optional ENG-11–13 only if authorised/feasible. ENG-15 separate deployment review.

For end-of-week goal, prioritise a locally runnable historical demonstration with clear known limitations if environment and approvals permit, not a fully validated enterprise deployment. Estimates and release scope to agree at preflight. Do not bypass Must controls or fabricate inputs to meet a deadline.

## Requirement-to-test trace

| Requirement | Backlog | Acceptance or blocked positive path |
|---|---|---|
| FR-001 | ENG-01/08 | Import permitted allowlist immutably with manifest, source scope, actual ingestion metadata; fail/unavailable labelled. Live adapter and SLA blocked. No source writes. |
| FR-002 | ENG-03 | Search existing exact authorised identifiers by type; safe no-match and stock measures/times; no warehouse records claimed without source. |
| FR-003 | ENG-04/12 | Linked distinct episodes, source record references, unresolved relationship states, origin-aware navigation. CR-004 optional private draft separate. |
| FR-004 | ENG-04/05 | Each material fact shows CSV/record ID and recorded event/snapshot time where supplied, actual import time distinct; freshness unknown/historical unless policy set. |
| FR-005 | ENG-04/05 | 135 missing first signals, 305 missing physical counts and 151 missing alternate counts remain missing; historical data not current, zero distinct from empty. |
| FR-006 | ENG-04/05 | Display actual inconsistent IDs in authorised context without asserting unrelated events conflict; approved cross-source comparisons pending. |
| FR-007 | ENG-05/08 | Approved versioned field/event-specific authority logic; unknown when absent; conflicts never hidden. Positive customer authority selection blocked. |
| FR-008 | ENG-11 | Should, default off. Grounded evidence summary evaluated before enablement; deterministic manual fallback. |
| FR-009 | ENG-11 | Mandatory if AI enabled: inspectable support per material fact, validate references/re-authorise, withhold unsupported material claims; no fake citations. |
| FR-010 | ENG-05/06/09 | Existing evidence shows historical data; no rules or donor identity/inputs implies not evaluated or unavailable; approved positive risk & transferability path blocked. |
| FR-011 | ENG-06/10/13 | Distinct risk vs replacement status; historical timestamps cannot confirm complete receipt, dedup scope/policy; in-app positive validation blocked, email optional. |
| FR-012 | ENG-02/14 | Server denies cross-scope search/detail/evidence/alerts/admin/caches/AI/draft; access revocation/audit checked; generic no-accessible-match. |

## Non-functional trace (30 requirements; no current pass claims)

| IDs | Verification and dependency |
|---|---|
| NFR-001–005 | Observe p95 search/workspace/AI if enabled and evaluation delay after usable input, agreed workload/tenants/concurrency. Instrument and report actual measurements; PRD 2s/3s/15s/60s and capacity targets provisional. ENG-05/08/11/14; no performance result yet. |
| NFR-006–008 | Availability boundary and 99.9% target, RPO ≤1h and RTO ≤4h remain proposed; restore/rollback and dependency outage exercise after hosting decision. ENG-14/15. |
| NFR-009–010 | Source failure last-known or unavailable labels and AI-off core fallback; actual failed connector when available, no fake state. ENG-05/08/11/14. |
| NFR-011–013 | Approved identity with expired/revoked access denial, RBAC/server enforcement, isolation negative tests; ENG-02/14. |
| NFR-014–019 | Transport encryption, storage encryption/key mgmt, secrets/rotation, audit, retention/minimisation/deletion and privacy/residency/vendor review; actual infra and customer policy required. ENG-02/14/15. |
| NFR-020–022 | If AI enabled, 100% material support and zero unsupported claims/unauthorised disclosure on evaluated cases only; injection and access challenge; fallback. ENG-11/14. |
| NFR-023–024 | Exact raw preservation and reproducible import/hash/versioned mappings and approved rules/model configuration. ENG-01/05/11/14. |
| NFR-025–026 | Accessibility WCAG 2.2 AA target, keyboard/focus/contrast/semantic labels, representative task completion target 90% subject to validated users/test plan; ENG-03/04/06/07/14. No real user test completed. |
| NFR-027–028 | Real instrumented timings, failures/freshness, queue/rule/AI errors and action/runbook; measure PX-001 eligible adoption and time boundaries only from actual events. ENG-14/15. |
| NFR-029–030 | Versioned interfaces, automated regression, CI review, controlled release/rollback; prove recovery and repeatable run. ENG-00/14/15. |

## Initial test fixtures and expected results (existing evidence only)

- Import original eight allowlisted files; verify exact counts, primary-key shape and hashes from TD-002; no generated datasets. Test failure via actual denied/invalid request or interrupted import, not fabricated operational data.
- Search a permitted existing simulation identifier and compare raw row, type and provenance; query missing/broken references and no-access scope without inventing operational records. For Northstar ticket/exception links verify 1,121 valid, 45 blank, 3 broken; preserve the orphan event INV-2001366 and two mismatches INV-2001015/INV-2002981.
- Use an existing Meridian historical snapshot and a row with blank alternate stock. Compare raw measure/time and known zero vs absent; absence of donor identity or policy must suppress transferability/recommendation. Use existing timestamp-only replacement evidence; must not label completed successful delivery.
- Exercise authorization by requesting existing records of another existing fictional customer namespace via all API paths under a restricted test principal; use actual configuration/account tests, not fabricated customer operational records. Never expose prohibited existence in UI/errors/logs.
- Validate navigation, contextual return, focus/keyboard, source uncertainty, user role and no data changes. Test telemetry events generated by actual test runs, not made-up operational traces.
- Positive live source, current stock, authorised recommendation and verified receipt tests remain blocked until actual approved source inputs/rules. No positive scenario data may be generated; mark tests blocked, not passed.

## Handover decision

D-27 PM approved ADR-001 candidate A, demo scope boundary, authorised local engineering execution and backlog order. Start ENG-00/01 using [local implementation handoff](LOCAL_IMPLEMENTATION_HANDOFF.md). Engineering preflight determines runnable versions, environments, branch, dependencies and estimates; security review must approve access design before serving data, model/drafts/email only after separate policy review. Do not claim production/customer readiness or proceed to hosting without separate authorisation. Product and UX approvals remain intact; PRD untouched.
