# Requirements Traceability and Acceptance Criteria

**Status:** Draft v0.1, discovery-stage traceability  
**Source of truth:** `docs/prd/PRD.md` (PRD v0.2)  
**Approval:** No requirements or acceptance criteria in this document are approved for delivery.

> Atlas Operations Intelligence and Northstar are fictional portfolio-simulation entities. Discovery estimates are simulated stakeholder inputs, not verified production data. This matrix connects candidate requirements to evidence and validation work; it does not imply customer commitment, system access or technical feasibility.

## Traceability matrix

| PRD ID | Candidate capability | User/problem evidence | Proposed value | Testable acceptance direction | Key unresolved validation |
|---|---|---|---|---|---|
| FR-01 | Consolidated shipment evidence view | Northstar workflow spans TMS, WMS and carrier portals; conflicting observations reported | Reduce context switching and make evidence easier to inspect | For a test shipment, show each available observation with source, event time and ingestion time; do not suppress conflicting observations | Which systems can be integrated, what fields/history are available, latency and permissions |
| FR-02 | Field-specific source provenance and authority | Booking, warehouse departure, carrier movement and delivery confirmation have different sources | Avoid unsupported single-source conclusions | Every displayed fact identifies its source and relevant field; any authority rule is configurable/documented and exposes conflicts | Customer validation of field-level authority and exception cases |
| FR-03 | Exception detection and categorisation | Categories exist but are not consistently applied across customers | Improve consistency and triage | Map raw category to an approved taxonomy while retaining raw value and mapping version; unknown categories remain visible | Taxonomy, eligibility definition, false-positive tolerance |
| FR-04 | Prioritisation support | No consistent severity framework; priority may depend on customer value, delay or urgency | Help teams identify cases needing attention | Display explainable priority factors; never silently auto-escalate or override customer policy | Severity policy, user roles, escalation thresholds |
| FR-05 | Investigation assistance and summaries | Manual lookups, carrier/warehouse contact and handoffs | Reduce repetitive synthesis effort | Summary cites underlying evidence and timestamps; unsupported fields are marked unknown; user can inspect source records | Evidence access, summary evaluation set, acceptable error rates |
| FR-06 | Recommended next steps | Teams contact carrier, warehouse or regional operations under varying circumstances | Make next action clearer and more consistent | Recommendation includes rationale, evidence and uncertainty; consequential action requires human approval | Approved playbooks, action permissions, operational liability |
| FR-07 | Ticket linkage and lifecycle visibility | Ticket ownership passes between teams; reopen/repeat behaviour is not well categorised | Improve accountability and rework analysis | Ticket timeline shows status transitions, team handoffs and linked shipment/exception where available | Ticket platform, status mapping, linkage quality |
| FR-08 | Operational measurement and analytics | Stakeholder estimates suggest workload; no verified export or formal first-time resolution KPI | Establish trustworthy baseline and measure pilot outcomes | Metrics calculated from documented event definitions, cohort rules and data lineage; unknowns/missingness reported | Authorised data export, active-time measurement, reopen window |
| FR-09 | Human review, feedback and correction | Northstar expects human review for consequential decisions | Preserve accountability and improve quality | Users can reject/correct AI-generated output; corrections are logged with role, timestamp and reason category | UX workflow, retention, feedback governance |
| FR-10 | Tenant isolation, access control and auditability | Enterprise data spans operational systems; security/privacy review is required | Protect customer data and support enterprise adoption | Tests demonstrate tenant isolation, role-based access and auditable access to evidence/actions | Identity model, security requirements, data residency and retention |

## Cross-cutting acceptance principles

1. **Evidence traceability:** any generated summary or recommendation must link to the source observations used.
2. **Temporal clarity:** show source event time separately from ingestion time where both exist.
3. **Uncertainty:** missing, stale, conflicting and unverified evidence must be distinguishable.
4. **No fabricated certainty:** the system must not decide which source is correct without a validated field-specific rule or human confirmation.
5. **Human accountability:** no external communication, ticket closure, SLA waiver or operational action is executed autonomously in the discovery MVP hypothesis.
6. **Measurement integrity:** active investigation time, waiting time and elapsed resolution time remain separate.
7. **Tenant boundaries:** no customer may access another tenant's shipment, ticket, evidence or derived output.
8. **Auditability:** source evidence, AI output, user correction and consequential action are attributable and timestamped.

## Definition of ready for an individual requirement

A requirement is not ready for delivery until it has:
- a named user and validated job-to-be-done;
- evidence and source references;
- agreed scope and non-goals;
- data availability and privacy assessment;
- testable acceptance criteria;
- failure/uncertainty behaviour;
- dependency and owner;
- priority rationale;
- product decision authority approval.

## Current status

All FR-01 through FR-10 remain candidate requirements. The PRD is a discovery baseline, not an approved MVP. The schema specification in `project_workspace/06_Data_Dictionary_and_Schemas/NORTHSTAR_DATA_MODEL.md` is also draft and awaits review. No synthetic row generation is authorised by this document.
