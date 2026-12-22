# Product Requirements Document: Atlas Operations Intelligence

| Field | Value |
|---|---|
| Version | 1.4 (conditional design baseline; CR-001–004 including private saved investigation progress) |
| Date | 2026-12-18 (draft); 2026-12-21 (conditional design approval); 2026-12-22 (CR-001, CR-002, CR-003 and CR-004 approved by PM) |
| Owner | Awunti Elan, AI Product Manager (simulation) |
| Product authority | Sarah Mitchell, VP Product (simulation) |
| Sponsor | Daniel Brooks, COO (simulation) |
| Status | MVP scope approved in simulation; PRD approved by PM for solution design and technical discovery only |
| Decision gate | UX design and technical discovery authorised; not authorised for implementation or deployment |

Atlas, Northstar, Meridian and all named stakeholders are fictional portfolio-simulation entities. All existing operational datasets are synthetic simulation inputs, not production exports. No live customer relationship, commercial commitment, deployed system or proven benefit is represented. This version consolidates the latest in-chat product definition and reconstructs the detailed specifications for review where the exact earlier wording was unavailable.

## 1. Problem and product objective

Logistics teams spend active work time searching for and reconciling shipment, warehouse, carrier and inventory evidence. Delayed, missing or contradictory updates can also postpone intervention and generate rework. Atlas will be a read-only operational intelligence layer over authorised customer systems, helping people find, trust, understand and act on evidence while protecting their data. Source integrations remain read-only; optional CR-004 saves private investigation draft metadata in Atlas-owned state only. It is not a replacement for the TMS, WMS, carrier portal, ticket system or inventory system.

External enterprise logistics and distribution customers come first. Internal Atlas Operations is a separate secondary reuse opportunity, not automatically in scope. Initial scenario planning assumptions (16-week pilot, CAD 450,000, five engineers and two AI/ML specialists) remain unapproved. No third customer validation or willingness-to-pay commitment is established.

## 2. Discovery evidence and limitations

| Source | Evidence | Classification and limitations |
|---|---|---|
| Northstar Distribution | 90-day ticket investigation; 1,169 tickets; 1,865 exceptions; 15 confirmed later duplicates and 4 probable later duplicates | Existing simulation data, not production evidence; relationship problems retained and eligibility rules recorded |
| Northstar | 114/1,000 eligible tickets reopened in 14 days (11.4%); 120/1,000 through extraction (12.0%); 150 validated reopen events | Derived simulation result using DR-001/002; not verified customer performance |
| Northstar | Preliminary lookup 18.9 min, reconciliation 31.9 min per applicable ticket, 1,062.4 active hours over 90 days | Previously reported derived simulation measures; different populations; require source and definition revalidation; no proven savings |
| Meridian Retail Distribution | 189 proactive and 936 reactive shortage records, 1,125 unique case and shipment IDs | Original discovery simulation files restored and checked; shortage-only cohort, not all investigations |
| Meridian | 3,600 investigations, 1,260 proactive and 2,340 reactive; 35% proactive | Simulated stakeholder estimates; no complete investigation population supplied; cannot validate rate or causal prevention |
| Internal Atlas Operations | Fragmented systems, inconsistent severity/ownership, active investigation and waiting | Separate internal stakeholder estimates, not external baseline |

Existing original discovery files may be analysed within the simulation; fabricated supplemental operational histories, Group A/B scenarios and the 3,600-row manufactured master are not admissible evidence of root cause, preventability, recoverability or customer outcomes. No missing information is to be generated. Request customer-provided records or mark unknown. See [data provenance](../../project_workspace/00_Project_Governance/DATA_PROVENANCE.md) and [discovery synthesis](../../project_workspace/03_Customer_Discovery/DISCOVERY_SYNTHESIS.md).

## 3. Users and workflows

Primary: Operations Coordinator (shipment investigation) and Inventory Planner (disruption risk and stock availability). Secondary: Operations Manager (triage, oversight) and Customer Service Agent (verified status for communication). Supporting: System Administrator (tenant access, configuration and source health). Personas are derived hypotheses, not direct validation with individual end users. See [personas and journeys](../../project_workspace/08_Product_Design_and_Workflows/PERSONAS_AND_JOURNEYS.md).

Current: detect/report → assign → search multiple sources → reconcile or wait for confirmation → decide/escalate → document/communicate.
Future: detect or search → open unified workspace → inspect source, freshness, missing/conflicting data → review evidence/optional AI summary or evidence-backed transfer recommendation for shortage → human decision and existing-system action → record outcome in existing workflow. Atlas does not execute operational actions.

## 4. Approved MVP scope

| ID | Capability | Priority |
|---|---|---|
| MVP-01 | Unified operational information, including inventory search and contextual stock comparison; private saved investigation drafts (Should sub-feature) | Must core |
| MVP-02 | Source and freshness visibility | Must |
| MVP-03 | Cross-system discrepancy detection | Must |
| MVP-04 | AI-assisted investigation summaries | Should |
| MVP-05 | Explainable proactive risk alerts, including store stock shortage estimates, evidence-backed transferability and source/quantity recommendations, and stock replacement receipt notifications | Must |
| Cross-cutting | Security, tenant isolation, source traceability and human control | Must |

Non-goals: predictive shortage model, automated replenishment/cancellation/redirection, autonomous operational actions, automated ticket closure or contact with customers, replacement of operational platforms, universal source-of-truth, speculative financial savings. Internal adoption and advanced analytics not automatic MVP scope.

## 5. Functional requirements (PRD-001 to PRD-005)

Each requirement includes persona, story, business rules and measurable acceptance criteria. All Must requirements are gates to the relevant MVP capability; FR-008 is Should, FR-009 mandatory whenever AI is enabled. Exact thresholds, roles, schemas and connector contracts require discovery with customers and engineering.

### FR-001: Read-only source integration (Must; MVP-01)
**Story:** As an Operations Coordinator, I want authorised TMS, WMS and carrier evidence accessible in one place so I can avoid repeated manual lookups.
**Business rules:** Tenant-scoped authorised read-only connectors; retain immutable source records/IDs, event and ingestion times; no writes to source systems; failures leave last-known evidence visibly stale; exact connectors and field mapping TBD; for the approved FR-002 inventory lookup, assess authorised inventory/stock sources (including relevant WMS data) without assuming a new connector or production access. CR-003 additionally requires feasibility assessment of donor stock, commitments, protected demand/safety stock, transfer eligibility and dispatch/arrival inputs for deterministic recommendations; no new source access assumed.
**Acceptance:** Given an authorised source and valid record, when retrieved, then its source ID, value, timestamps and tenant are retained. Given an unavailable source, when a workspace is requested, then available data remains accessible with the unavailable source identified. Given a write request, then it is rejected and no upstream record changes.

### FR-002: Search by operational and inventory identifiers (Must; MVP-01)

**Stories:**
- As an Operations Coordinator, I want to find an authorised shipment, exception or ticket by identifier so I can open the correct investigation.
- As an Inventory Planner, I want to search by product/SKU ID or store/warehouse ID, and optionally combine product and location, so I can find available inventory and stock records without manually searching multiple systems.
- As an Inventory Planner assessing a shortage, I want to compare existing observations for its SKU across authorised stores and warehouses, retaining the shortage context (CR-003).

**Business rules:** Search only within the user's authorised customer/tenant and location scope. Match exact identifiers first; distinguish shipment, exception, ticket, product/SKU and location types; allow selection among permitted matches. For inventory results, preserve the SKU and location reference and source-defined stock measure, units, source record, timestamps and freshness where supplied. Do not equate on-hand, available or reserved stock, invent a value, infer current stock from an old record or treat missing data as zero. Show only authorised existing data; distinguish missing, stale and unavailable information where it is safe to do so. No operational writes, inventory adjustments or replenishment. Customer inventory source, schemas, permitted locations and exact quantity definitions remain subject to technical discovery. Contextual comparison preserves the alert SKU, destination, shortage estimate, rule horizon and evaluation time; filter by authorised location type. Display distinct stock measures, units, provenance and freshness; transferability/recommendation governed by FR-010. Do not equate on-hand with transferable stock, reveal unauthorised locations or aggregate incompatible observations.

**Acceptance criteria:**
- Given a valid accessible shipment, exception or ticket ID, when searched, then the correct record type and available links appear.
- Given a valid accessible product/SKU ID, when searched, then existing authorised stock records are returned with their product and location context, source-defined quantity and units where supplied, and provenance/freshness.
- Given a valid accessible store or warehouse ID, when searched, then existing authorised stock records at that location are returned; with a SKU filter, only matching authorised records are shown.
- Given ambiguous accessible matches, then the user can distinguish the record types or SKU/location combinations and select the intended record.
- Given a missing quantity, timestamp or source record, then the result shows the relevant gap as unknown/missing; stale or unavailable information is labelled and no current quantity is inferred.
- Given an authorised shortage alert, when stock comparison is opened, then its existing SKU/context is preserved and only accessible matching store/warehouse observations appear, with distinct source measures, units, provenance and known times; a no-accessible-observations state does not imply zero stock.
- Given a nonexistent or unauthorised identifier, then a generic no-accessible-match response is shown without disclosing record existence, location, stock or another tenant's data.

### FR-003: Unified investigation workspace (Must; MVP-01)
**Story:** As an Operations Coordinator, I want the relevant linked shipment, exceptions, tickets and source events together so I can understand context.
**Rules:** One shipment may have multiple distinct exception episodes; maintain raw values and source-specific events; don't conflate episodes; retain missing relationships as unresolved; inventory evidence only where available/authorised; inventory search results may open a read-only SKU/location evidence view in the workspace, without assuming a shipment or exception link. For shortage alerts, retain context in the comparison sub-view, enable original evidence review and return to alert without modifying it (CR-003); no unsupported transfer recommendation.
**Acceptance:** Given a shipment with multiple episodes, when opened, then each episode is distinguishable and source events are inspectable. Given missing relationship or source data, then the workspace shows the gap without inventing a link. Given an authorised SKU/location result, then the workspace displays the available inventory evidence and its provenance; absent shipment/exception links remain unknown or not applicable. Given a permitted shortage alert, the comparison view retains the alert context, displays permitted comparison and recommendation evidence, and returns without acknowledgement or closure. Given no data, then a clear empty state is shown.

**CR-004: Private saved investigation progress (Should sub-feature; MVP-01).** Core FR-003 remains Must; saved drafts are independently Should and may be deferred, without blocking the core workspace. All security, privacy, audit and data integrity rules apply if enabled.

**Story:** As an Operations Coordinator or Inventory Planner, I want to explicitly save and resume an interrupted investigation, so I can continue verification without repeating earlier searches or mistaking older observations for current facts.

**Rules:** Atlas-owned private draft state only, not a source-system edit. With customer-approved policy, store minimal permitted linked record/episode/alert references, owner/tenant, selected workspace view, unresolved check state, last saved time/version and optionally permitted user-entered notes explicitly labelled unverified. No copied source payloads or credentials; do not generate notes, cases, timestamps representing operational events, or missing evidence; user notes are not verified facts or automatically used as AI evidence. Privately list appropriately authorised drafts in My investigations. Require owner/tenant/location authorisation at save/list/resume/delete and each evidence access; protect notes and references including revoked or expired access, hidden counts and caches. Re-authorise and refresh source evidence on resume, separately label saved draft metadata vs current evidence, disclose changed/missing/stale observations and re-evaluate or suppress affected FR-010 shortage/transfer recommendations using current approved rules. No unsupported cached recommendation. Explicit save, truthful success/failure/unsaved state, concurrency/version conflict handling without silent overwrite, policy-governed deletion/retention, encrypted state and appropriate audit/restore. Customer note/privacy/retention policy, storage, identity, concurrency and feasibility pending. No sharing, handover/assignment, official ticket state, acknowledgement, closure, automated communication, stock reservation/transfer or source write.

**CR-004 acceptance criteria (when enabled):**
- Given an authorised existing workspace and approved draft policy, when Save progress is used, then minimal permitted private draft context, version and recorded save time are stored to Atlas-owned state and shown with truthful save status; no customer source system changes.
- Given a valid accessible saved draft, when resumed, re-check current access, retrieve latest permitted evidence, distinguish saved metadata from current facts, identify new/stale/unavailable data and re-evaluate or withhold affected recommendations; user sees unresolved personal checks rather than an inferred official case status.
- Given another owner/tenant or revoked access/expired/deleted draft, do not return restricted draft, notes, reference content or existence; reject unauthorised actions across API/cache.
- Given failure/interrupted save or concurrent version conflict, disclose actual status without false success or silent overwrite; policy-permitted delete/retention and audit events work without sensitive payload leakage.
- Given customer-authorised notes, display user provenance/unverified label and do not treat them as verified operational evidence or automatically ingest into AI. Given disabled or deferred saved-progress feature, the core investigation workspace remains usable.

### FR-004: Source and freshness visibility (Must; MVP-02)
**Story:** As an investigator, I want origin, timestamps and freshness displayed for each material fact so I can judge reliability.
**Rules:** Display source system and record ID, source event timestamp and retrieval/ingestion timestamp where available; freshness thresholds configurable by source/field and approved; distinguish unavailable timestamp from recent data.
**Acceptance:** Given a sourced value, when displayed, then its origin and known timestamps can be inspected. Given a value beyond configured freshness limit, then stale state is displayed. Given unknown event time, then freshness is unknown rather than current.

### FR-005: Missing, stale or unavailable information (Must; MVP-02)
**Story:** As an Inventory Planner, I want gaps labelled so that I do not make a decision using assumptions.
**Rules:** Missing, stale, unavailable and not applicable are separate states; never impute data or use zero as missing; show last known value and timestamp where available; distinguish connector failure from absent record.
**Acceptance:** Given a required field is blank, then it is labelled missing rather than populated. Given an unavailable source with existing cached record, then the last known timestamp and stale/unavailable status appear. Given no source record, then no current value is inferred.

### FR-006: Cross-system discrepancy detection (Must; MVP-03)
**Story:** As an Operations Coordinator, I want material contradictions highlighted so I can investigate them.
**Rules:** Compare mapped same-field or same-event facts within appropriate time/context; preserve both raw observations; use approved deterministic mapping, tolerances and timestamps; distinguish conflict, stale and incomplete; no automatic correction.
**Acceptance:** Given comparable contradictory values, when evaluated using an approved rule, then both facts, timestamps and reason are displayed. Given updates at legitimately different stages, then conflict is not asserted solely from inequality. Given insufficient data, then result is unknown.

### FR-007: Field-specific authority rules (Must; MVP-02/03)
**Story:** As an investigator, I want to know which source is authoritative for a specific fact and why.
**Rules:** Customer-approved versioned field/event-specific rules only; TMS booking, WMS physical departure, carrier movement, proof of delivery are discovery examples, not universal assumptions; authority never suppresses conflicting evidence; stale source or undefined rule may require human verification.
**Acceptance:** Given an applicable approved rule and valid data, then preferred source and reason/version are shown. Given no rule or invalid/stale authoritative source, then no verified conclusion is asserted. Given a conflict, then alternatives and uncertainty remain inspectable.

### FR-008: AI-assisted investigation summary (Should; MVP-04)
**Story:** As an investigator, I want a concise evidence-based summary so I can reduce manual synthesis.
**Rules:** Permission-checked retrieval, tenant isolation, existing evidence only, distinguish observed facts from hypotheses, identify missing/contradictory data; no claim of root cause or outcome without evidence; no autonomous action. Treat retrieved text as untrusted data; protect instructions from prompt injection. Model and retrieval design TBD.
**Acceptance:** Given sufficient authorised evidence, then summary includes facts, relevant conflicts, unknowns and evidence references. Given inadequate or conflicting evidence, then it states limitations, not invented conclusions. Given malicious retrieved instructions or inaccessible record, then it ignores instruction and exposes no protected data. Given AI failure, then the deterministic workspace remains usable.

### FR-009: Verifiable AI source references (Must if AI enabled; MVP-04)
**Story:** As an investigator, I want every material factual AI statement tied to its source so that I can verify it.
**Rules:** Validate citations against retrieved authorised source records and the claim; source references reveal record/source/timestamps; unsupported material facts are removed or explicitly unknown. No fake citations; do not reveal another tenant or restricted fields.
**Acceptance:** Given a generated factual statement, then an authorised supporting source is inspectable. Given absent, invalid or contradictory support, then the claim is withheld or uncertainty clearly stated. Given access has been revoked, then reference content is not returned.

### FR-010: Explainable risk detection, estimated store shortage and transfer recommendations (Must; MVP-05)

**Stories:**
- As an Inventory Planner, I want risk signals identified from existing timely data so I can investigate earlier.
- As an Inventory Planner, I want an alert when a customer-approved deterministic rule estimates a store/SKU stock shortage using store inventory and demand information so I can assess whether to intervene.
- As an Inventory Planner, I want to see how much each eligible alternative store/warehouse can transfer as of the latest valid data and an evidence-backed recommended source/quantity, so I can reduce manual manager calls and make a human decision (CR-003).

**Rules:** Use deterministic customer-approved rules, versions and input provenance. Distinguish severity (estimated impact/urgency) from confidence (quality of evidence). Store-shortage estimates use only authorised existing store/SKU inventory measures, demand/requirements for a customer-defined time horizon, and relevant supply/receipt observations where provided and approved. Exact formula, units, thresholds, horizon, treatment of committed or incoming stock and freshness criteria require customer and engineering validation; expected supply must not be represented as received stock. Preserve source values and units, identify the estimate as rule-derived, and explain inputs, rule/version, evaluation time and assumptions specified by the approved rule. Missing/stale/conflicting critical inputs yield unknown/insufficient evidence; never infer demand, stock or a risk probability, or fabricate an input. No predictive ML model and no autonomous intervention.

**Acceptance criteria:**
- Given sufficient authorised evidence meeting an enabled rule, then the risk item records triggering facts, rule version, timestamp and severity/confidence separately.
- Given authorised timely inventory and demand information for the same store/SKU, compatible units and an approved rule/horizon, when the rule determines a shortage risk, then the in-app risk alert identifies store, SKU, rule-derived estimate, horizon, input values, source references and evaluation time; it does not assert an observed stockout without evidence.
- Given insufficient, stale or incompatible critical inputs, then uncertainty is displayed and no unsupported shortage or confirmed risk is asserted.
- Given a disabled rule or no threshold match, then no corresponding risk alert is produced; distinguish evaluated no-match from not evaluated.

**CR-003 transferability and recommendation rules:** Use valid authoritative available-to-transfer quantity if the customer supplies one and its context covers the SKU, source, destination and applicable time; otherwise derive only from sufficient authorised, compatible, fresh inputs under an approved versioned rule. Respect relevant donor stock, commitments/reservations, outstanding movements, local demand, protected safety/minimum stock, product/location movement eligibility, units/pack limits and dispatch limits. Deduct only non-overlapping obligations not already reflected in the source measure; never infer or treat missing inputs as zero, or assume incoming stock is physically available before verified receipt. Label source-reported vs rule-derived quantity, as-of timestamps, freshness, rule/version where applicable and original source references. An empty or unevaluated result is not a verified zero.

Recommend an eligible source and quantity only when the destination shortage estimate and horizon are valid, compatible SKU/units, donor transferable quantity, destination eligibility and relevant dispatch/arrival constraints are verified, and customer-approved prioritisation/quantity rules apply. Suggested quantities must not exceed the documented remaining shortage or verified transferability, respect movement and package limits, and must protect donor requirements. If multiple sources later permitted under customer rules, cap combined suggestions to shortage and avoid double counting stock; no optimisation engine committed. Show shortage coverage, rationale, supporting evidence and timestamps. Display source-provided arrival information if available and authorised; do not invent transit time, costs, geography, or promise arrival. If critical inputs or applicable rule absent/stale/conflicting, withhold affected recommendation, explain evidence gaps, distinguish unverified from evaluated no eligible stock, and permit existing manual verification process. Re-evaluate on opening/refresh and source updates where supported; invalidate old recommendation after stale, changed, contradictory or revoked evidence, and recheck before action. Quantity is as-of information, not reserved or guaranteed availability. Human decides and executes only in existing customer system. No automatic transfer, allocation, reservation, replenishment, record edits or alert closure; FR-011 actual receipt verification remains independent. Exact formulas, source contracts, freshness/refresh limits, priority/eligibility and shipment constraints and technical feasibility require customer and engineering validation.

**CR-003 acceptance criteria:**
- Given an authorised valid available-to-transfer source observation or sufficient inputs and approved rule, show transferable quantity/units for eligible location, source-reported or rule-derived label, input references, as-of/evaluation times and freshness, applicable rule/version and reason.
- Given mismatched stock measures, unknown protected stock or obligations, stale or conflicting critical inputs, or inappropriate source/rule, preserve original observations and mark transferability unknown/unverified; do not double count commitments, assume zero deductions, or imply receiving/transferability from carrier tracking alone.
- Given a valid shortage and verified eligible source under approved rule, display recommended origin and quantity, coverage and rationale with evidence; quantity remains within shortage, donor transferable cap, pack/movement and donor protection constraints. A verified positive donor quantity but missing recommendation input does not establish a viable transfer.
- Given no approved recommendation policy, unknown arrival/eligibility where required, missing evidence, or invalidated/revoked access, withhold recommendation and display permitted reason/unknown state without existence leakage. Distinguish evaluated zero from unverified quantity and no verified recommendation; do not show outdated quantity as current.
- Given changed evidence and a refresh, re-evaluate or suppress affected suggestion; no stock is reserved, guaranteed, changed or transferred, no source-system action occurs, and no alert is automatically resolved. Actual receipt still requires FR-011 proof.

### FR-011: Alerts and operational notifications (Must in-app; Should email; MVP-05)

**Stories:**
- As an Operations Manager, I want actionable risk alerts directed to authorised users so cases can be triaged.
- As an Inventory Planner, I want confirmation when replacement stock sent from a warehouse or alternative store has been received at its destination store, so I can verify the delivery outcome.

**Rules:** In-app risk alerts and stock replacement receipt notifications are mandatory; email remains optional after approval and privacy review. Separate risk alerts from operational success notifications. For a replacement, use existing authorised and reliably linked replacement/transfer, source and destination location, product/SKU, requested quantity, actual received quantity, units and destination receipt evidence/time where supplied. A successful complete delivery notification requires affirmative destination receipt evidence and sufficient matching quantity information, under a customer-approved completion rule. Carrier transit/delivery status alone, missing quantities, ambiguous linkage or unknown receipt does not establish a successful complete stock replacement. Distinguish partial receipt, completion unknown and confirmed complete receipt; do not silently infer remaining quantity or current stock. Show proof/source reference and timestamp; do not mark a shortage resolved solely because receipt is confirmed. Only entitled recipients; duplicate alert control per rule/episode or verified replacement/receipt identity under approved policy. No automated replenishment, record edits, escalation, closure or source-system action; acknowledgement/routing requirements remain TBD.

**Acceptance criteria:**
- Given a valid risk item and entitled recipient, then an in-app alert is visible and links to evidence.
- Given a reliably linked authorised stock replacement from a warehouse or alternative store and verified destination receipt meeting the approved completion rule, then a distinct successful replacement notification displays SKU, origin, destination, requested and received quantities/units, actual receipt timestamp and supporting source reference.
- Given recorded partial receipt, then show partial status and verified quantity, not complete success. Given ambiguous linkage, missing quantity, receipt or other critical evidence, then show the relevant unknown/unconfirmed state without a success claim.
- Given repeated equivalent triggers/receipt events, then duplicate notifications are grouped or suppressed under the configured policy without merging distinct transfers.
- Given unavailable email or AI, then in-app function remains available. Given unauthorised recipient, then notification content or existence is not sent or displayed.
- Given any notification, no source record, ticket or stock quantity is changed automatically.

### FR-012: Role-based access and tenant isolation (Must; all MVP)
**Story:** As a System Administrator, I want users to access only permitted customer information so that tenant data is protected.
**Rules:** Default deny; tenant and role enforced server-side for search, APIs, connectors, alerts, summaries, comparison/recommendation views, private drafts/notes when enabled, source references, logs and caches; least privilege; revoke access promptly; auditable access and configuration changes; no cross-tenant retrieval or disclosure.
**Acceptance:** Given two tenants with overlapping IDs, when user A requests tenant B's data via any path, then no record or existence information is disclosed. Given revoked permissions, then subsequent requests are denied, including AI and cached retrieval. Given an authorised action, then the relevant audit event is recorded without sensitive payload leakage. If CR-004 enabled, private drafts have owner-level as well as tenant/role/location authorisation and revocation enforcement.

## 6. Non-functional requirements (PRD-006)

All numeric targets are proposed design/pilot targets, not approved SLAs. Validate load profile, measurement boundary, available data and cost before implementation.

| ID | Requirement and proposed acceptance direction |
|---|---|
| NFR-001 | Search latency p95 ≤ 2 seconds under agreed representative workload; measure end-to-end response with authorised data. |
| NFR-002 | Workspace latency p95 ≤ 3 seconds under agreed workload; partial data/failure labelled. |
| NFR-003 | AI summary latency p95 ≤ 15 seconds if AI enabled; bounded timeout and clear fallback. |
| NFR-004 | Risk evaluation within 60 seconds after usable source data is available, not after real-world event occurrence; measure event-to-evaluation stages separately. |
| NFR-005 | Capacity: agree representative tenant volumes and concurrent users; load test at expected peak before pilot. |
| NFR-006 | Availability target 99.9% across defined service boundary; dependencies and exclusions documented. |
| NFR-007 | Recovery-point objective ≤ 1 hour for Atlas-owned persistent state, subject to engineering review. |
| NFR-008 | Recovery-time objective ≤ 4 hours for Atlas-owned services; demonstrate restore in test. |
| NFR-009 | Graceful connector failure: show source health and last-known data; no silent stale-as-current. |
| NFR-010 | AI degradation: search, workspace, provenance and deterministic alerts remain usable when AI is unavailable. |
| NFR-011 | Authentication via approved identity mechanism; invalid/expired sessions denied. |
| NFR-012 | RBAC and least privilege; permission tests cover all privileged paths. |
| NFR-013 | Tenant isolation across storage, queries, cache, retrieval, alerts and exports; negative tests required. |
| NFR-014 | Encrypt data in transit using approved protocols; test insecure connections are rejected. |
| NFR-015 | Encrypt sensitive persisted data with approved key management and access policy. |
| NFR-016 | Secure secret handling and rotation; prohibit secrets in code, prompts and logs. |
| NFR-017 | Audit access, changes, AI/policy use and security decisions with actor, tenant, time and event type; restrict and protect logs. |
| NFR-018 | Data minimisation and customer-approved retention/deletion; verify deletion and access revocation paths. |
| NFR-019 | Privacy/residency and vendor processing constraints reviewed by Security before pilot; no assumed permission. |
| NFR-020 | AI evidence grounding and citation validation; evaluation gate: 100% material factual evidence coverage and valid references on evaluated test cases. |
| NFR-021 | AI accuracy gate: zero unsupported material factual claims on evaluated test cases; unknown/conflicting evidence disclosed. |
| NFR-022 | AI security: no unauthorised disclosure on evaluated tests; exercise injection, permission, and cross-tenant challenges. |
| NFR-023 | Preserve original source records and lineage; no overwritten or fabricated operational data. |
| NFR-024 | Version and audit rule, threshold, prompt/model and mapping changes where applicable; reproduce evaluated configuration. |
| NFR-025 | Accessibility target WCAG 2.2 AA; test keyboard access, focus, contrast and semantic labels. |
| NFR-026 | Usability target: 90% of representative users complete core tasks without help in agreed moderated/unmoderated tests. |
| NFR-027 | Operational observability for latency, failures, queue/processing delays, source freshness and alert/AI errors. |
| NFR-028 | Actionable operational alarms and runbooks for critical failures; exercise escalation before pilot. |
| NFR-029 | Controlled releases and rollback; verify recoverable deployment and configuration change. |
| NFR-030 | Maintainability: documented integration contracts, versioned interfaces and automated regression tests for core requirements. |

## 7. Success measurement (PRD-007)

See [KPI framework](../../project_workspace/07_KPI_and_Analytics/KPI_DEFINITIONS_AND_BASELINE.md). Northstar lookup 18.9 and reconciliation 31.9 minutes per applicable ticket are preliminary, distinct denominators, not additive. Proposed 50% reduction hypotheses: 9.45 and 15.95 min, respectively. Reopening reference 11.4% in simulation; no approved reduction commitment. Intervention lead time baseline unknown; +25% proposed hypothesis only after definition/baseline. In Meridian no complete denominator exists to validate proactive investigation rate. Measure active time, waiting and elapsed separately. CR-003 measurement hypotheses: compare alternative-source lookup active time, manual store-manager verification/call count per eligible shortage investigation, recommendation eligibility/coverage and correct donor-stock protection against customer-verified evidence. Define denominators, timestamps, baseline and investigation outcome before evaluation; no numerical improvement commitment or validated baseline. CR-004 Should measurement: compare repeat active lookup minutes and successful resume of eligible interrupted investigations using current authorised evidence; distinguish elapsed waiting; baseline unknown and no target committed. Any monetary benefit requires actual attributable customer/Finance evidence. AI gates assess an evaluated set only and do not guarantee production accuracy.

## 8. Dependencies, risk and rollout (PRD-008)

| Dependency or risk | Owner for proposed validation | Required outcome |
|---|---|---|
| Source contracts, integration access, semantics and latency | James Carter / customer system owners | Authorised source inventory, field mapping and feasible connector plan |
| Field authority, freshness, risk severity and routing rules | Thomas / Rachel / customer operators | Approved policy and adjudication workflow |
| Transferability, donor protection, eligibility and recommendation policy (CR-003) | Customer inventory/transport owners / James Carter | Approved stock and obligation semantics, time/units, eligibility, capacity, prioritisation/quantity and arrival constraints; fresh authorised evidence and feasibility; no assumptions or fabricated inputs |
| Private draft persistence, refresh, ownership, retention and concurrency (CR-004 Should) | James Carter / David Wilson / customer data owners | Customer-approved note/content, privacy/retention policy; access tests, conflict/save recovery, re-authorisation and refresh; estimate before delivery commitment |
| UX validation | Emily Rodriguez / representative operators | Tested core tasks, journeys and accessible prototypes |
| AI quality, retrieval and cost | Priya Sharma | Evaluate deterministic alternative and AI grounding/security gates; no model architecture selection yet |
| Privacy, identity and isolation | David Wilson | Threat model, security review, retention and pilot authorisation |
| KPI validity and financial attribution | Customer operations / Robert Evans | Denominator, measurement plan, actual records and approved attribution |
| Capacity, delivery estimates and funding | James Carter / Daniel Brooks | Feasibility estimate and separate executive commitment |

Pilot prerequisites: PM/VP design-baseline review (completed in simulation), data owner permission, customer validation of field/risk policies, UX and architecture review, approved security plan, measured baseline, acceptance tests and executive investment approval. Next: UX design, technical discovery, AI evaluation design and engineering backlog development. No deployment authorised.

## 9. Change control and approvals

- MVP scope approved by Awunti Elan and Sarah Mitchell in role-play; no additional scope inferred.
- 2026-12-21: Awunti Elan explicitly approved PRD v1.0 as the conditional baseline for solution design and technical discovery, following the simulated VP review. No functional scope change. See [formal review](../reviews/prd-v1.0-review.md).
- 2026-12-22: Awunti Elan approved change CR-001 (D-14) extending FR-002 to explicitly include read-only product/SKU and store/warehouse inventory search. FR-001 and FR-003 have limited consequential clarifications; the five MVP capabilities and 12 FR / 30 NFR totals remain unchanged. See [CR-001](../../project_workspace/13_Change_and_Decision_Records/CR-001_Inventory_Search.md). VP/technical/customer review is not inferred.
- 2026-12-22: Awunti Elan approved CR-002 (D-18): FR-010 deterministic store/SKU stock-shortage estimation and FR-011 evidence-backed successful replacement receipt notifications from warehouse or alternative store. These are additions within MVP-05; no predictive model, source writes or autonomous action. See [CR-002](../../project_workspace/13_Change_and_Decision_Records/CR-002_Store_Shortage_and_Replacement_Notifications.md). No customer/VP/engineering sign-off inferred.
- 2026-12-22: Awunti Elan approved CR-003 (D-21), revised UX-009 Option B: contextual alternative stock comparison, as-of transferable quantities and evidence-backed deterministic source/quantity recommendations (FR-002/003/010; supporting FR-001/004–007/012). Human execution only; no automation, reservation or guaranteed availability. Exact policy, data access, customer/VP/engineering/security validation pending. See [CR-003](../../project_workspace/13_Change_and_Decision_Records/CR-003_Alternative_Stock_Transfer_Recommendations.md). Five MVP capabilities, 12 FRs and 30 NFRs retained; conditional design/discovery only.
- 2026-12-22: Awunti Elan approved CR-004 (D-22), UX-010 Option B private saved investigation progress as a Should sub-feature of FR-003; core workspace remains Must. Atlas-owned minimal private state only; no source writes, shared case management or automated action. Customer/privacy/security/engineering validation and implementation priority/feasibility pending. See [CR-004](../../project_workspace/13_Change_and_Decision_Records/CR-004_Saved_Investigation_Progress.md). Five MVP capabilities, 12 FRs and 30 NFRs retained; conditional design/discovery only.
- Delivery, budget, architecture and numerical targets remain unapproved.
- Scope changes require explicit decision and traceability. Keep original data immutable and use only already available discovery/customer-supplied operational data. Missing facts remain unknown and are requested from the customer.
