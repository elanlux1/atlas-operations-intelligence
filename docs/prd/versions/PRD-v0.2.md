# Product Requirements Document (PRD)
## Atlas Operations Intelligence

| Field | Value |
|---|---|
| Document status | Draft v0.2, discovery baseline |
| Last updated | 10 December 2026 |
| Product | Atlas Operations Intelligence |
| Organisation | Atlas Logistics Technologies (fictional simulation) |
| Product manager | Awunti Elan (simulation role) |
| Executive sponsor | Daniel Brooks, COO (scenario stakeholder) |
| Product decision authority | Sarah Mitchell, VP Product (scenario stakeholder) |
| Discovery status | In progress; no MVP or architecture approved |

> **Simulation and evidence notice:** Atlas Logistics Technologies, Northstar Distribution and all named stakeholders are fictional entities used for a portfolio simulation. No live customer production system, customer export, deployment, commercial commitment or production AI system is represented. All numeric evidence below is labelled by origin. Do not present these figures as independently verified operational facts.

---

## 1. Executive summary

Atlas is investigating whether an operational intelligence product can help enterprise logistics teams investigate shipment exceptions more effectively. Early discovery suggests employees move between transportation management systems (TMS), warehouse management systems (WMS), carrier portals and human contacts to reconcile incomplete, delayed or conflicting shipment information.

The product hypothesis is that presenting relevant shipment evidence with its source, timestamp, freshness and uncertainty, then assisting with investigation summaries and next steps, could reduce active manual investigation effort and improve operational understanding.

The product is intended primarily for external enterprise logistics customers. Internal Atlas Operations may be a secondary reuse opportunity, but internal needs do not automatically enter the external product's MVP.

**Current recommendation:** continue discovery and validate the problem, customer segment, data access, operational baselines and willingness to pay before approving MVP scope, targets, architecture, budget or delivery commitments.

## 2. Business context and planning assumptions

Atlas is modelled as a B2B SaaS provider serving logistics providers, distributors and large retailers.

The simulation includes an ambition to explore a controlled pilot within 16 weeks, an indicative CAD $450,000 planning envelope, five engineering resources, two AI/ML specialists and three prospective enterprise customers. These are scenario assumptions only. They are not approved funding, allocated capacity, customer commitments or a delivery forecast.

## 3. Product vision and objective

**Vision:** help logistics operations teams establish a timely, evidence-based understanding of shipment exceptions across fragmented operational systems.

**Discovery objective:** determine whether a secure, customer-integrated operational intelligence capability can materially reduce active investigation effort and improve the quality and consistency of exception handling.

The objective is not to build an AI chatbot for its own sake. AI is a candidate means of supporting specific user tasks; deterministic rules, search, integrations or workflow improvements may be more appropriate for some requirements.

## 4. Users and stakeholders

### 4.1 Primary user hypotheses
- Operations coordinators investigating shipment exceptions.
- Transportation operations staff investigating carrier delays and delivery failures.
- Warehouse operations staff validating physical movement and departure events.
- Customer service staff needing verified information for customer communication.
- Operations support staff resolving data discrepancies.

These personas are hypotheses derived from the Northstar workflow and require validation across additional customers.

### 4.2 Stakeholders
- **Sarah Mitchell, VP Product:** product direction and MVP decision authority in the simulation.
- **Daniel Brooks, COO:** executive sponsor in the scenario.
- **Thomas Anderson, Northstar VP Supply Chain Operations:** external prospective-customer interview participant.
- **Michael Chen, Atlas Director of Operations:** internal stakeholder interview participant.
- **Engineering, AI/ML, Security, UX, Finance and Sales leaders:** required discovery participants; not yet validated through interviews in this project.

## 5. Evidence base and discovery findings

### 5.1 Northstar Distribution, external prospective customer

Thomas Anderson described a Canada/US distribution operation using a TMS, WMS and carrier portals. Exact vendor products, Atlas modules in use, integration permissions, data contracts and system access are **unknown**.

**Customer-reported estimates from the simulated follow-up:**
- Approximately 12,000 shipments per month.
- Approximately 1,000 exceptions per month.
- Approximately 400 exceptions requiring manual investigation per month.
- Approximately 22 minutes average active investigation effort per manually investigated case.
- Complex cases may take 45 minutes or longer.
- Waiting for carrier or warehouse responses may add 1 to 3 hours or more of elapsed time.
- Around eight employees across Operations and Customer Service regularly contribute, with other teams contacted as needed.
- Indicative fully loaded labour cost of CAD $38/hour, not independently validated.
- Around 30% of relevant exceptions may be communicated proactively before a customer asks; this is a stakeholder estimate and is not a measure of resolution before inquiry or SLA breach.
- No formal first-time-resolution KPI was identified. Reopens are tracked, but reasons are not consistently categorised.

These are simulated stakeholder estimates, not measured production baselines.

**Workflow described by Northstar:**
1. Customer Service or an Operations coordinator identifies an exception.
2. A ticket is created and assigned to a team.
3. An employee checks the TMS, carrier portal and, where needed, warehouse records.
4. The employee contacts a carrier or warehouse colleague if information remains unclear.
5. Findings are recorded in the ticket.
6. Customer Service communicates the outcome.

**Ownership described:**

| Exception category | Typical owner described |
|---|---|
| Carrier delay | Transportation |
| Warehouse delay | Warehouse Operations |
| Missing tracking | Customer Service / Operations |
| Delivery failure | Transportation |
| Data discrepancy | Operations Support |

Ownership and severity rules are not consistently standardised, according to the stakeholder.

**Field-specific source-of-truth model described:**

| Fact being established | Source identified by Northstar |
|---|---|
| Shipment booking | TMS |
| Physical warehouse departure | WMS |
| Carrier movement | Carrier tracking system |
| Delivery confirmation | Carrier proof of delivery |

This is a critical design constraint: there is no single universal source of truth. Authority must be evaluated for the particular field/event, source, timestamp and business context.

**Illustrative customer case:** TMS showed in transit, WMS showed not departed, and the carrier portal had no update. A warehouse supervisor confirmed departure while the WMS synchronisation was delayed. The stakeholder estimated approximately 40 minutes to investigate. This is a discovery example, not a system-recorded case.

Thomas expressed interest in helping employees understand conflicting updates, reduce manual investigation, see shipment status and identify cases needing attention. He expects human review for consequential decisions. This is interest, not a purchase commitment or approved feature request.

### 5.2 Atlas Operations, internal stakeholder

Michael Chen described preliminary internal estimates of approximately 18,000 monthly shipments and 12% receiving some form of operational exception, equivalent to approximately 2,160 exceptions per month. The population and calculation basis need clarification, and not every exception requires manual investigation.

Indicative investigation examples from Michael:

| Investigation type | Estimated effort |
|---|---:|
| Simple tracking check | 5 minutes |
| Carrier follow-up | 15 minutes |
| Warehouse investigation | 20 minutes |
| Conflicting information | 30+ minutes |

Atlas categories mentioned were carrier delay, missing tracking update, warehouse delay, delivery failure and data discrepancy. Categories and severity are not consistently applied across customers. Ticket ownership may pass between teams; customer service may contact Operations after a customer complaint; employees may contact carrier or warehouse supervisors as workarounds.

These are internal stakeholder estimates and qualitative findings, not validated operational telemetry.

### 5.3 Derived workload arithmetic

Using Northstar's simulated stakeholder estimates:
- 400 manual investigations × 22 minutes = 8,800 minutes = **146.7 active investigation hours/month**.
- 146.7 hours × CAD $38/hour = approximately **CAD $5,573/month of labour-capacity equivalent**.

This is a derived capacity estimate, not cash savings, avoidable cost or verified financial benefit. It excludes waiting time and depends on unverified estimates.

A separate exercise used 100 reopened cases × 15 minutes each. That produces 25 hours, but **both inputs are hypothetical and unconfirmed**. Do not combine this scenario with the baseline or use it in a business case until ticket-level evidence validates reopen volume, reasons and incremental effort.

## 6. Problem statement and opportunity

Enterprise logistics teams may spend substantial active effort investigating shipment exceptions because relevant information is distributed across systems, updates arrive at different times, and discrepancies require manual verification and cross-team coordination.

The opportunity is to make the evidence needed for investigation easier to find and interpret, while preserving the distinction between observed facts, stale or missing data, conflicts and machine-generated interpretation.

The problem's prevalence, severity, economic impact and commonality across the target market remain to be validated.

## 7. Product principles

1. **Evidence before inference:** show the underlying source, event time, received time and freshness wherever available.
2. **Field-specific authority:** never assume one platform is authoritative for every shipment fact.
3. **Uncertainty is visible:** distinguish confirmed, conflicting, missing, delayed and inferred information.
4. **Human accountability:** recommendations support employees; they do not silently make consequential operational decisions.
5. **Customer-specific configuration:** workflows, data sources and escalation rules may differ by customer.
6. **AI only where useful:** use deterministic logic for deterministic tasks; introduce AI only where it improves a validated user outcome.
7. **Privacy and tenant isolation by design:** customer data must remain appropriately segregated and access-controlled.
8. **Measurable value:** define baselines and event semantics before setting improvement targets.

## 8. Candidate scope

No MVP scope is approved. The following capabilities are candidates for validation.

### 8.1 Candidate functional requirements

| ID | Candidate requirement | Priority/status | Validation needed |
|---|---|---|---|
| FR-01 | Retrieve or display shipment information from authorised connected sources | Candidate, unapproved | Source systems, API access, permissions and coverage |
| FR-02 | Present a consolidated shipment investigation view | Candidate, unapproved | User research and minimum useful fields |
| FR-03 | Display source identity, event timestamp, ingestion/received timestamp and freshness | Candidate, unapproved | Timestamp semantics and source capabilities |
| FR-04 | Identify missing, stale or conflicting information without silently resolving the conflict | Candidate, unapproved | Conflict definitions and false-positive tolerance |
| FR-05 | Show field-specific source authority or customer-configured precedence rules | Candidate, unapproved | Customer governance and exception handling |
| FR-06 | Provide an evidence-linked investigation summary | Candidate, unapproved | Summary accuracy, citations and user trust |
| FR-07 | Suggest next investigative steps with supporting evidence and uncertainty | Candidate, unapproved | User validation and safe action boundaries |
| FR-08 | Support exception classification and prioritisation | Candidate, unapproved | Taxonomy, severity policy and customer variation |
| FR-09 | Preserve investigation activity and user review history | Candidate, unapproved | Audit requirements and integration constraints |
| FR-10 | Support human confirmation, correction and escalation | Candidate, unapproved | Roles, permissions and workflow ownership |

### 8.2 Non-goals pending further evidence
- Automatically changing shipment status or customer delivery commitments.
- Automatically declaring one source correct when evidence conflicts.
- Replacing customer TMS, WMS, carrier systems or ticketing systems.
- Automatically contacting carriers, warehouses or customers.
- Guaranteeing SLA compliance or preventing all late deliveries.
- Building a universal logistics data platform before validating a focused workflow.
- Treating internal Atlas workflows as mandatory MVP scope.
- Committing to any named model, vendor, cloud architecture or integration before technical/security review.

## 9. User workflow hypothesis

**Current-state workflow:** identify exception → create/assign ticket → inspect multiple systems → contact relevant team/partner → reconcile evidence → record finding → communicate outcome.

**Candidate assisted workflow:** identify shipment/exception → retrieve authorised source events → display source and freshness → surface missing/conflicting data → provide evidence-linked summary and suggested checks → employee verifies/corrects/escalates → record outcome.

The future-state flow is a hypothesis, not a validated design. It must be tested with users and mapped to real customer permissions and system capabilities.

## 10. Data and integration requirements

### 10.1 Candidate data entities
- Shipment and shipment reference identifiers.
- Exception and exception classification.
- Ticket and ticket parent/related shipment identifiers.
- Ticket status history and reopen events.
- Investigation activity events.
- Source-system updates and source event timestamps.
- Customer communications and SLA events, where authorised.
- Source authority/configuration metadata.
- User identity, role and audit events.

### 10.2 Minimum provenance for source events
Where available, capture customer/tenant, shipment key, source system, source record/event ID, business event type, event time, received/ingested time, update time, status/value, source confidence/quality metadata and lineage. Exact field availability is unknown until integration discovery.

### 10.3 Data requirements and constraints
- Use customer-authorised data only.
- Preserve original source values and timestamps.
- Do not overwrite conflicting events with an inferred value.
- Handle duplicate, delayed, out-of-order and missing updates.
- Define identity matching and cross-system shipment linkage.
- Define retention, residency, access, deletion and audit requirements with Security.
- Do not assume Northstar's systems expose APIs or that Atlas already has an integration.
- Synthetic data may be used for development and evaluation only when labelled and structurally separated from real customer data.

## 11. AI behaviour, evaluation and safeguards

Potential AI-assisted tasks include summarising a case, explaining why two records appear inconsistent, classifying free-text exception descriptions, retrieving relevant evidence and suggesting next checks.

**Required safeguards for any future implementation:**
- Every factual claim in an investigation summary should link to its source record/event where possible.
- Show event time and data freshness; do not treat ingestion time as event time.
- Explicitly state when information is missing, stale, contradictory or insufficient.
- Do not fabricate events, sources, reasons or confidence.
- Do not infer that a shipment departed or was delivered without supporting authoritative evidence.
- Require human confirmation before consequential operational actions or customer commitments.
- Log model/version, retrieved evidence, generated output, user correction/approval and action outcome as appropriate.
- Provide fallback to source records and deterministic workflows when AI is unavailable or confidence is inadequate.
- Evaluate factual accuracy, evidence attribution, conflict handling, abstention, classification performance, latency and user correction rate on representative, permissioned test cases.

Model choice, retrieval design, confidence thresholds and quantitative quality gates are TBD pending AI/ML and Security review.

## 12. Non-functional requirements to validate

| Area | Candidate requirement |
|---|---|
| Security | Strong tenant isolation, least privilege, secure secrets, encryption in transit/at rest and auditable access |
| Privacy | Data minimisation, purpose limitation, retention/deletion controls and customer-approved processing |
| Reliability | Graceful handling of source outages, partial data and delayed events |
| Observability | Traceable ingestion, integration failures, latency, AI output and user feedback |
| Performance | Response-time targets to be set after workload and integration profiling |
| Scalability | Capacity assumptions to be based on validated customer volumes and peak patterns |
| Explainability | Evidence and source attribution for generated summaries and recommendations |
| Accessibility/usability | Validate with representative operational users |
| Interoperability | Customer-specific integration contracts and version handling |
| Auditability | Preserve relevant user actions, approvals, corrections and source lineage |

No numerical service-level objective or compliance certification is approved.

## 13. KPI framework and baseline status

Metrics must distinguish active labour from elapsed time. Start/end events, exclusions and source fields must be agreed before baseline calculation.

| KPI | Proposed definition | Current evidence/status |
|---|---|---|
| Active investigation time | Sum of active investigation intervals from first substantive investigation action to verified resolution, excluding waiting intervals | Northstar estimate: about 22 min average for 400 manual investigations/month; not telemetry-verified |
| Elapsed resolution time | Time from exception/ticket creation to verified resolution, including waiting | Stakeholder says carrier/warehouse waiting may add 1–3+ hours; no measured baseline |
| Manual investigation rate | Manually investigated eligible exceptions ÷ all eligible exceptions | Northstar estimates 400 manual investigations out of about 1,000 exceptions/month; denominator and eligibility need validation |
| Reopen rate | Distinct resolved tickets reopened within a defined window ÷ distinct resolved tickets eligible for that window | No validated baseline; reason coding inconsistent |
| First-time resolution | Cases resolved without a reopen or repeat investigation within a defined observation window ÷ eligible resolved cases | No formal KPI identified; 72% previously discussed was illustrative only and must not be used as baseline |
| Evidence completeness | Investigations with required source evidence captured ÷ eligible investigations | No baseline |
| Discrepancy detection quality | Correctly identified material discrepancies versus adjudicated reference cases | No baseline; requires labelled evaluation set |
| Proactive communication rate | Relevant exceptions communicated before customer inquiry ÷ relevant exceptions | Approx. 30% stakeholder estimate for proactive communication; not resolution before inquiry or SLA breach |

### 13.1 Derived capacity scenario
The Northstar estimates imply approximately 146.7 active investigation hours/month (400 × 22 minutes). At the stakeholder-estimated CAD $38/hour, this is about CAD $5,573/month of labour-capacity equivalent. This must not be described as cash savings.

### 13.2 Target-setting rule
Do not set or publish a reduction target until the baseline, cohort, exclusions, observation window and data quality are agreed. Earlier illustrative ideas such as 25 to 5 minutes, 72% first-time resolution, under 5% reopens or 30% to 80% proactive activity are not approved targets and are excluded from the current KPI commitment.

## 14. Acceptance criteria for discovery and future MVP definition

The discovery phase is considered ready for an MVP decision only when:
1. At least three prospective customer workflows have been documented or the product leadership explicitly revises the research plan.
2. The target user, highest-value problem and customer segment are supported by comparative evidence.
3. Active investigation and elapsed resolution metrics have agreed event definitions and a credible baseline method.
4. Reopen events can be linked to tickets/shipments and classified by reason, or the data limitation is explicitly accepted.
5. Required source systems, data access permissions, integration methods and field-level authority rules are documented for the proposed pilot customer.
6. Engineering and AI/ML have assessed feasibility, deterministic alternatives, effort and dependencies.
7. Security has reviewed data classification, tenant isolation, privacy, retention and AI processing requirements.
8. Candidate requirements have priorities, acceptance criteria, traceability to evidence and named decision owners.
9. Product leadership has explicitly approved MVP scope, success measures, resourcing and delivery assumptions.

These are proposed discovery exit criteria, not evidence that the criteria have already been met.

## 15. Risks, dependencies and mitigations

| ID | Risk/dependency | Potential impact | Required response |
|---|---|---|---|
| R-01 | Delayed, missing or inconsistent source events | Incorrect interpretation | Preserve source/time lineage; define freshness and field authority |
| R-02 | Customer integration complexity/access restrictions | Scope and schedule uncertainty | Validate vendor, API, permission and contract details |
| R-03 | AI unsupported conclusions | Operational harm and loss of trust | Evidence-linked output, abstention and human review |
| R-04 | Customer workflows differ materially | Over-generalised product | Compare additional customer discovery |
| R-05 | Weak or inconsistent ticket data | Unreliable KPIs | Profile status history, IDs, event timestamps and reason codes |
| R-06 | Privacy/security obligations not yet known | Pilot blocked or data misuse | Security and legal review before real data processing |
| D-01 | Engineering architecture and capacity assessment | Feasibility unknown | Engage Engineering |
| D-02 | AI/ML evaluation and build-versus-buy assessment | AI scope unknown | Engage AI/ML |
| D-03 | Customer data permissions and integration access | Data availability unknown | Confirm with customer and Security |
| D-04 | Commercial validation and willingness to pay | Business case unknown | Engage Sales/Finance and customers |

## 16. Open questions

### Customer and commercial
- Do the other prospective customers experience the same problem and with similar severity?
- Which exception types create the greatest operational and customer impact?
- What is the actual cost of active investigation, rework, SLA penalties and chargebacks?
- Who owns the budget and what outcome would justify purchase?
- Would customers pay for this capability, and how would they evaluate it?

### Workflow and data
- What ticketing platform and event history does Northstar use?
- Can ticket IDs be linked reliably to shipment IDs and duplicate tickets?
- Can status-history logs identify explicit reopen events and repeat investigations?
- What are the exact TMS, WMS and carrier systems and their access mechanisms?
- What data fields, timestamps, update frequency and retention are available?
- How are severity, ownership and escalation rules configured?

### Technical, AI and security
- Which tasks require AI versus deterministic rules/search?
- How should customer-specific source authority be configured and governed?
- What happens when sources remain contradictory?
- What privacy, residency, retention and customer contractual controls apply?
- What audit trail is required for generated summaries and human decisions?

## 17. Next steps and ownership

| Sequence | Activity | Expected output | Status |
|---|---|---|---|
| 1 | Validate Northstar ticketing/event data availability and baseline definitions | Data feasibility and metric specification | Not started |
| 2 | Interview two additional prospective customers | Comparative discovery evidence | Not started |
| 3 | Observe frontline Atlas Operations workflow | Internal current-state map | Not started |
| 4 | Interview Engineering, AI/ML, Security, UX, Finance and Sales | Feasibility, risk and commercial inputs | Not started |
| 5 | Define canonical data model and provenance | Reviewed schema/data dictionary | Not started |
| 6 | Evaluate AI versus deterministic solution options | Feasibility and evaluation plan | Not started |
| 7 | Prioritise requirements and define MVP acceptance criteria | MVP proposal | Not started |
| 8 | Obtain product/security/commercial approvals | Decision record and approved plan | Not started |

## 18. Approval and change control

This PRD is a discovery baseline, not an approved delivery specification. Product direction, MVP scope, target metrics, budget, architecture and pilot commitments remain open.

Changes must be traceable to new evidence, an explicit assumption change or a stakeholder decision. Update the decision log, assumptions, RAID, source register and requirements traceability when relevant.

| Role | Responsibility |
|---|---|
| Product Manager (simulation) | Maintain PRD, evidence traceability and discovery coordination |
| VP Product | Product direction and MVP decision authority |
| COO | Executive sponsorship and investment decision in the scenario |
| Engineering / AI-ML / Security | Feasibility and control reviews within their domains |
| Customer stakeholders | Validate their own workflows and reported operational facts |

**Version history**
- v0.1: Initial discovery draft.
- v0.2: Consolidated customer/internal evidence, clarified provenance, requirements, KPI definitions, AI safeguards, acceptance criteria and open decisions.

