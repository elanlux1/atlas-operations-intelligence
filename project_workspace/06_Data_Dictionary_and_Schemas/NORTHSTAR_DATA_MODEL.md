# Northstar Operational Data Model and Schema Specification

**Status:** Draft v0.2, option A accepted for simulation design  
**Scope:** Northstar Distribution simulation dataset only  
**Last updated:** 10 December 2026  
**Approval state:** Not approved for synthetic row generation

> **Simulation notice:** Northstar and all stakeholders are fictional. This document defines a proposed analytical schema, not a confirmed customer export, production database contract, integration specification or approved architecture. Field availability must be validated with the customer and its system owners before implementation.

## 1. Design principles

1. Preserve source evidence. Do not overwrite a source-system value with an inferred or AI-generated value.
2. Keep event time and ingestion/recording time separate.
3. Represent field-specific authority. No global source-of-truth flag.
4. Distinguish active investigation effort from elapsed time and waiting.
5. Model ticket reopens and repeat tickets separately.
6. Retain provenance, source identity and confidence/verification state for derived facts.
7. Use stable synthetic identifiers and explicit tenant/customer scope.
8. Missing, unknown and not applicable are different states. Do not silently convert missing values to zero or false.

## 2. Proposed dataset layout

Proposed logical entities/tables:

| Entity | Grain | Primary key | Purpose |
|---|---|---|---|
| shipments | One shipment | shipment_id | Shipment identity and booking context |
| exceptions | One detected exception episode | exception_id | One distinct operational issue episode associated with a shipment |
| exception_status_history | One exception lifecycle transition | exception_status_event_id | Auditable exception episode lifecycle |
| tickets | One support/operations ticket | ticket_id | Work item raised to investigate an issue |
| ticket_status_history | One status transition | status_event_id | Auditable ticket lifecycle |
| investigation_events | One investigation activity or interval | investigation_event_id | Active work, waiting and evidence-gathering |
| reopen_events | One explicit reopen or repeat-work linkage | reopen_event_id | Reopen and repeat investigation analysis |
| system_updates | One source-system observation/update | system_update_id | Shipment state observations from TMS/WMS/carrier sources |
| customer_communications | One inbound or outbound communication | communication_id | Customer inquiry and proactive communication |
| sla_events | One SLA milestone or breach evaluation | sla_event_id | SLA clock, milestone and breach evidence |

Each record should include `tenant_id` where applicable. For this simulation, use a stable synthetic tenant identifier such as `northstar_demo`; it is a dataset partition key, not a real customer identifier.

## 3. Shared conventions

### 3.1 Types and serialization
- IDs: string, opaque, stable and unique within the dataset. Do not encode personal data.
- Timestamps: ISO 8601 UTC strings, e.g. `2026-11-18T14:05:00Z`. Preserve original timezone separately if supplied.
- Dates: ISO 8601 date, `YYYY-MM-DD`.
- Durations: integer seconds. Use null when unknown; zero means measured zero.
- Boolean: true/false only when known. Use null for unknown.
- Enumerations: controlled lowercase snake_case values; maintain an accompanying code list.
- Monetary values: decimal numeric plus ISO currency code. Northstar labour estimate is CAD, but do not assume every customer cost uses CAD.
- Source payloads: store only approved, minimised fields. No raw personal data or unrestricted payload dumps in the portfolio dataset.

### 3.2 Common provenance fields
Where relevant, include:
- `tenant_id`: customer/data partition.
- `source_system`: named source if confirmed; otherwise a generic source class such as `tms`, `wms`, `carrier_portal`, `ticketing`, `human_contact`.
- `source_record_id`: original record identifier, if available and authorised.
- `source_event_id`: source event identifier, if available.
- `source_event_at`: time the source says the event occurred.
- `ingested_at`: time the analytical dataset received the record.
- `recorded_at`: time the record was entered in the source system, if distinct and available.
- `data_origin`: `customer_reported_estimate`, `source_export`, `derived`, `synthetic`, or `unknown`.
- `verification_status`: `unverified`, `customer_confirmed`, `source_verified`, `adjudicated`, or `not_applicable`.

These fields are proposed. A customer export may not expose all of them.

## 4. Entity specifications

### 4.1 shipments
**Grain:** one shipment identity.  
**Primary key:** `shipment_id`.  
**Foreign keys:** referenced by exceptions, tickets (optional direct link), system_updates, communications and SLA events.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| shipment_id | string | Yes | Synthetic canonical shipment key; map source IDs separately |
| tenant_id | string | Yes | Customer partition |
| customer_shipment_ref | string | No | Customer-facing reference; use synthetic value in sample data |
| booking_source_system | enum/string | No | TMS/source class that created booking; exact vendor unknown |
| booked_at | timestamp | No | Booking timestamp |
| origin_location_code | string | No | Minimized location code; avoid unnecessary address data |
| destination_location_code | string | No | Minimized location code |
| planned_departure_at | timestamp | No | Planned departure |
| actual_departure_at | timestamp | No | Confirmed actual departure, with source evidence |
| planned_delivery_at | timestamp | No | Planned delivery |
| delivered_at | timestamp | No | Delivery timestamp only when supported by evidence |
| service_level | string | No | Customer/carrier service level, if available |
| shipment_value_band | enum/string | No | Optional coarse band; avoid exact value unless justified |
| created_at | timestamp | Yes | Dataset/source creation time, specify which |
| updated_at | timestamp | No | Latest source update time |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

Do not put a single authoritative shipment status here. Status is time-varying and source-specific; preserve observations in `system_updates`.

### 4.2 exceptions
**Grain:** one distinct exception episode, not one shipment. **Option A is accepted:** a shipment may have multiple exception records, each with its own `exception_id`. Do not combine separate issue episodes into one shipment-level exception row. A new episode is created when a materially new issue is detected after a prior episode was resolved, or when an independently actionable issue occurs on the same shipment. Repeated observations of the same unresolved episode update its evidence, not its identity.

**Primary key:** `exception_id`.  
**Foreign keys:** `shipment_id`; optional `related_exception_id` for a confirmed recurrence/continuation relationship. Tickets reference an exception using `tickets.exception_id`; if source evidence shows one ticket can cover multiple exception episodes, add a bridge table rather than duplicating tickets.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| exception_id | string | Yes | Stable key for this specific exception episode |
| related_exception_id | string | No | Prior/related episode when a recurrence or continuation relationship is confirmed; do not populate from guesswork |
| episode_relationship | enum | No | recurrence, continuation, related_issue, unknown; only set when adjudicated |
| tenant_id | string | Yes | Customer partition |
| shipment_id | string | Yes | Shipment affected |
| exception_type | enum/string | Yes | carrier_delay, missing_tracking, warehouse_delay, delivery_failure, data_discrepancy, other, unknown |
| exception_description | string | No | Sanitised short description |
| detected_at | timestamp | Yes | First known detection time |
| detected_by | enum/string | No | system, customer_service, operations, carrier, warehouse, unknown |
| severity | enum/string | No | Preserve source severity; do not infer a unified severity until agreed |
| priority_basis | string | No | E.g. shipment value, delay, customer impact; current rules inconsistent |
| current_state | enum/string | No | Optional derived snapshot; event history remains authoritative |
| resolved_at | timestamp | No | Resolution time if verified |
| resolution_outcome | enum/string | No | Controlled outcome after taxonomy is agreed |
| linked_ticket_count | integer | No | Derived only; do not hand-enter |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

### 4.3 exception_status_history
**Grain:** one lifecycle transition for one exception episode. This is separate from ticket status history because an operational issue and the work item used to investigate it are not necessarily the same lifecycle.
**Primary key:** `exception_status_event_id`.  
**Foreign keys:** `exception_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| exception_status_event_id | string | Yes | Unique exception lifecycle event |
| tenant_id | string | Yes | Customer partition |
| exception_id | string | Yes | Exception episode |
| from_state | string | No | Prior state; null for initial state |
| to_state | string | Yes | New state, using a mapping agreed for the simulation |
| event_at | timestamp | Yes | Time the state transition occurred |
| recorded_at | timestamp | No | Time transition was recorded |
| actor_role | string | No | Sanitised role/system |
| transition_reason | string | No | Reason if captured |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

An exception episode should not be marked resolved solely because its ticket is closed. Define the operational resolution condition separately and preserve both lifecycles.

### 4.4 tickets
**Grain:** one ticket/case in the ticketing platform. A shipment may have multiple tickets; a ticket may reference more than one shipment only if the source supports it.  
**Primary key:** `ticket_id`.  
**Foreign keys:** `shipment_id` optional; `exception_id` optional; `parent_ticket_id` optional.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| ticket_id | string | Yes | Ticket identifier |
| tenant_id | string | Yes | Customer partition |
| shipment_id | string | No | Shipment link, if captured |
| exception_id | string | No | Exception episode link, if captured |
| parent_ticket_id | string | No | Parent/duplicate/related ticket link; relationship semantics must be confirmed |
| created_at | timestamp | Yes | Ticket creation time |
| created_by_role | enum/string | No | Sanitised actor role, not person name |
| ticket_category_raw | string | No | Original category without normalising away source value |
| ticket_category_normalized | enum/string | No | Derived mapping; retain mapping version |
| assigned_team | string | No | Team queue/owner |
| current_assignee_role | string | No | Role only for sample data |
| current_status | enum/string | No | Snapshot only; status history is preferred for lifecycle |
| first_resolved_at | timestamp | No | First transition to resolved/closed under agreed status mapping |
| latest_resolved_at | timestamp | No | Most recent resolution time |
| closed_at | timestamp | No | Final closure if distinct from resolution |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

### 4.5 ticket_status_history
**Grain:** one ticket status transition.  
**Primary key:** `status_event_id`.  
**Foreign keys:** `ticket_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| status_event_id | string | Yes | Unique transition event |
| tenant_id | string | Yes | Customer partition |
| ticket_id | string | Yes | Ticket |
| from_status | string | No | Prior status; null for initial state |
| to_status | string | Yes | New status |
| event_at | timestamp | Yes | Time transition occurred |
| recorded_at | timestamp | No | Time transition was recorded |
| actor_role | string | No | Sanitised actor role/system |
| transition_reason | string | No | Reason if captured |
| source_event_id | string | No | Original audit event ID |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

A transition to a resolved state followed by a transition back to an active state is an explicit reopen candidate. Status mappings must be agreed before calculating reopen rates.

### 4.6 investigation_events
**Grain:** one activity or one bounded work/wait interval. Prefer one row per interval; do not mix activity logs and elapsed durations without an event type.  
**Primary key:** `investigation_event_id`.  
**Foreign keys:** `ticket_id`, optional `exception_id`, `shipment_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| investigation_event_id | string | Yes | Unique event/interval |
| tenant_id | string | Yes | Customer partition |
| ticket_id | string | Yes | Work item |
| exception_id | string | No | Related exception |
| shipment_id | string | No | Related shipment |
| event_type | enum | Yes | investigation_started, investigation_activity, waiting_started, waiting_ended, investigation_paused, investigation_resumed, investigation_completed |
| activity_type | enum/string | No | tms_lookup, wms_lookup, carrier_lookup, phone_call, email, evidence_review, customer_update, other |
| interval_started_at | timestamp | No | Start of bounded interval |
| interval_ended_at | timestamp | No | End of bounded interval |
| active_duration_seconds | integer | No | Measured active work only |
| waiting_duration_seconds | integer | No | Measured wait only; do not double count |
| actor_role | string | No | Sanitised role |
| source_system | string | No | System/contact used |
| evidence_reference | string | No | Reference to system_update or approved evidence record |
| notes_sanitized | string | No | Minimal sanitised notes; no personal/sensitive data |
| measurement_method | enum | No | instrumented, user_logged, estimated, synthetic |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

If only start/end timestamps exist, duration is derived. If active and waiting intervals overlap, flag the record for review rather than summing both.

### 4.7 reopen_events
**Grain:** one explicit reopen or one linked repeat-investigation event. Keep event class explicit.  
**Primary key:** `reopen_event_id`.  
**Foreign keys:** `ticket_id`, optional `related_ticket_id`, `shipment_id`, `exception_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| reopen_event_id | string | Yes | Unique reopen/repeat event |
| tenant_id | string | Yes | Customer partition |
| event_class | enum | Yes | explicit_reopen, repeat_ticket, duplicate_ticket, repeat_investigation, suspected_repeat |
| ticket_id | string | Yes | Original or focal ticket |
| related_ticket_id | string | No | New/related ticket if separate |
| shipment_id | string | No | Shipment linkage |
| exception_id | string | No | Exception linkage |
| event_at | timestamp | Yes | Time reopen/repeat occurred |
| prior_resolution_at | timestamp | No | Previous resolution time |
| reopen_reason_raw | string | No | Original reason text if available and sanitised |
| reopen_reason_normalized | enum/string | No | Delayed_sync, conflicting_update, missing_information, incorrect_conclusion, unclear_ownership, customer_follow_up, other, unknown |
| trigger_source | enum/string | No | customer, carrier_update, warehouse_update, system_sync, internal_review, unknown |
| detected_by_rule | string | No | Detection method/version |
| classification_confidence | number | No | 0..1 only if an actual classifier assigns it |
| adjudication_status | enum | No | unreviewed, confirmed, rejected, ambiguous |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

Do not count every new ticket as a reopen. Report explicit reopen rate separately from repeat/duplicate ticket rate. Multiple reopen events may belong to one ticket.

### 4.8 system_updates
**Grain:** one observation/update from one source system about one shipment.  
**Primary key:** `system_update_id`.  
**Foreign keys:** `shipment_id`, optional `exception_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| system_update_id | string | Yes | Unique observation |
| tenant_id | string | Yes | Customer partition |
| shipment_id | string | Yes | Shipment |
| exception_id | string | No | Related exception |
| source_system | enum/string | Yes | tms, wms, carrier_portal, carrier_pod, other |
| source_record_id | string | No | Source record reference |
| source_field | string | No | Specific source field represented |
| observed_status_raw | string | No | Original status exactly as received |
| observed_status_normalized | string | No | Mapped status, with mapping version |
| event_at | timestamp | No | Time event occurred according to source |
| source_updated_at | timestamp | No | Source's own update timestamp |
| ingested_at | timestamp | Yes | Time our analytical pipeline received it |
| freshness_seconds | integer | No | Derived from defined reference time; document formula |
| payload_hash | string | No | Integrity reference, not raw payload |
| evidence_quality | enum | No | source_verified, customer_confirmed, inferred, unknown |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

Source authority is field-specific based on discovery: TMS for booking, WMS for physical warehouse departure, carrier tracking for carrier movement, carrier proof of delivery for delivery confirmation. This is a discovery finding to validate, not a universal technical rule. Conflicting observations must coexist; do not delete the losing observation.

### 4.9 customer_communications
**Grain:** one inbound or outbound communication event.  
**Primary key:** `communication_id`.  
**Foreign keys:** optional `ticket_id`, `exception_id`, `shipment_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| communication_id | string | Yes | Unique communication |
| tenant_id | string | Yes | Customer partition |
| ticket_id | string | No | Related ticket |
| exception_id | string | No | Related exception |
| shipment_id | string | No | Related shipment |
| direction | enum | Yes | inbound, outbound |
| channel | enum/string | No | email, phone, portal, other |
| communication_type | enum | No | customer_inquiry, proactive_update, carrier_contact, warehouse_contact, internal_handoff, other |
| occurred_at | timestamp | Yes | Communication time |
| actor_role | string | No | Sanitised sender/recipient role |
| outcome_code | string | No | Structured outcome if captured |
| content_summary_sanitized | string | No | Minimal summary; no raw message body in synthetic dataset |
| linked_evidence_id | string | No | Evidence/update reference |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

### 4.10 sla_events
**Grain:** one SLA clock milestone, pause/resume, target change or breach evaluation.  
**Primary key:** `sla_event_id`.  
**Foreign keys:** optional `ticket_id`, `exception_id`, `shipment_id`.

| Field | Type | Required? | Meaning / notes |
|---|---|---:|---|
| sla_event_id | string | Yes | Unique SLA event |
| tenant_id | string | Yes | Customer partition |
| ticket_id | string | No | Related ticket |
| exception_id | string | No | Related exception |
| shipment_id | string | No | Related shipment |
| sla_policy_id | string | No | Policy identifier if supplied |
| event_type | enum | Yes | clock_started, clock_paused, clock_resumed, target_reached, breached, waived, resolved |
| event_at | timestamp | Yes | Event time |
| target_at | timestamp | No | Applicable target time |
| elapsed_seconds | integer | No | Derived only under documented clock rules |
| pause_reason | string | No | Reason when paused |
| breach_status | enum | No | met, breached, pending, unknown |
| policy_version | string | No | SLA rule version |
| data_origin | enum | Yes | Provenance classification |
| verification_status | enum | Yes | Verification state |

Do not infer an SLA breach from a late shipment unless the applicable contractual policy and clock rules are known.

## 5. Relationships and cardinality

- shipments 1 -> many exceptions.
- shipments 1 -> many system_updates.
- shipments 1 -> many tickets in the real workflow; the exact ticket-to-shipment cardinality must be checked in source data.
- exceptions 1 -> 0..many exception_status_history events.
- exceptions 1 -> 0..many tickets in the proposed direct-link model; validate whether one ticket can cover multiple exception episodes.
- tickets 1 -> many ticket_status_history events.
- tickets 1 -> many investigation_events.
- tickets 1 -> 0..many reopen_events.
- tickets/exceptions/shipments 1 -> 0..many customer_communications.
- tickets/exceptions/shipments 1 -> 0..many sla_events.

If a source supports many-to-many links, introduce explicit bridge tables (for example `ticket_shipments` or `ticket_exceptions`) rather than duplicating records or storing comma-separated IDs. The bridge table is conditional on actual source relationships.

## 6. Reopen and repeat-work measurement rules

Publish separate measures:
1. **Explicit ticket reopen rate:** tickets with at least one confirmed transition from a resolved/closed state back to an active state, divided by eligible tickets resolved in the cohort.
2. **Repeat-ticket rate:** shipments/exceptions with a new ticket linked to a prior resolved ticket/exception within the agreed window, divided by eligible resolved cases.
3. **Duplicate-ticket rate:** tickets adjudicated as duplicates of an existing ticket.
4. **Repeat-investigation rate:** cases requiring substantive investigation again after a prior resolution, regardless of ticket status.

Define cohort, eligible status mapping, observation window and right-censoring rules before reporting. A ticket needs sufficient follow-up time to qualify for a 7-day reopen measure. Do not assume a 7-day window is approved.

## 7. Active time, waiting time and elapsed time

- Active investigation time: sum of non-overlapping intervals where a person is actively performing investigation work.
- Waiting time: intervals blocked on carrier, warehouse, system sync or another dependency.
- Elapsed resolution time: resolved timestamp minus the agreed case start timestamp, including waiting unless the KPI explicitly excludes it.
- Handoffs do not automatically add active time. Count the actual work intervals.
- Do not infer active time from ticket open duration.
- When the source does not instrument active time, label it estimated or collect through a validated sampling method.

## 8. Data quality and validation checks

- Primary keys are unique and non-null.
- Every exception episode links to exactly one shipment; a shipment may have zero, one or many exception episodes.
- Distinct exception episodes on the same shipment have distinct `exception_id` values; repeated observations of one unresolved issue do not create duplicate episodes.
- A recurrence link (`related_exception_id`) must point to an existing episode on the same shipment and must not form a self-link or cycle.
- Foreign keys resolve or are explicitly marked as orphan/unlinked.
- Event timestamps are valid; flag event time later than ingestion time only when timezone/clock skew cannot explain it.
- Status transitions follow an approved mapping; preserve raw status values.
- No negative durations; overlapping active intervals are reviewed.
- Duplicate source events are identified using source event ID or deterministic deduplication rules.
- Conflicting system observations are retained with source and timestamps.
- Normalized categories retain raw values and mapping version.
- Reopen event class is explicit; suspected events are not included in confirmed counts.
- Sensitive fields are excluded or minimised; role identifiers replace employee names in synthetic data.

## 9. Open decisions and validation questions

| ID | Question | Owner to consult | Why it matters |
|---|---|---|---|
| DM-01 | Which ticketing platform and export fields are available? | Northstar Operations / IT | Determines ticket IDs, audit logs and status history |
| DM-02 | Can tickets be linked to shipment and exception IDs reliably? | Northstar Operations / IT | Needed to identify repeat tickets and cross-system cases |
| DM-03 | What are the exact ticket statuses and which mean resolved/closed? | Northstar ticketing owner | Needed for reopen rate |
| DM-04 | Are status audit timestamps event time or record time? | Northstar IT | Avoids incorrect lifecycle durations |
| DM-05 | Can active work and waiting intervals be measured? | Operations / ticketing owner | Needed for active investigation KPI |
| DM-06 | Are source system timestamps and update histories exportable? | TMS/WMS/carrier system owners | Needed for freshness and conflict analysis |
| DM-07 | What are the approved SLA policies and pause rules? | Customer operations / commercial owner | Needed for SLA metrics |
| DM-08 | What data can be shared, retained and processed? | Security / privacy / customer | Determines data minimisation and access |
| DM-09 | Is ticket-to-shipment many-to-many in practice? | Northstar ticketing owner | May require bridge tables |
| DM-10 | Which category mappings are accepted by operations? | Northstar Operations | Prevents misleading normalisation |
| DM-11 | What operational event marks an exception episode as resolved, and when should a later issue be a new episode versus a continuation? | Northstar Operations | Defines episode boundaries and recurrence measurement |
| DM-12 | Can one ticket investigate more than one exception episode? | Northstar ticketing owner | Determines whether a ticket-exception bridge table is needed |

## 10. Synthetic data generation gate

Do not generate full-volume synthetic operational rows until:
- this schema is reviewed;
- entity relationships, exception episode boundaries and ticket status mapping are approved for the simulation;
- field-level provenance is defined;
- KPI event boundaries and cohort rules are agreed;
- synthetic generation constraints and reconciliation tests are documented.

Synthetic data must be labelled `data_origin=synthetic` and must never be represented as a real Northstar export. Synthetic data should be internally consistent across all entities and should include deliberate missingness, late-arriving updates, conflicting source observations, handoffs, waiting intervals, explicit reopens and repeat tickets only where those scenarios are labelled as constructed test cases.

## 11. Approved simulation modelling decision: one row per exception episode

**Decision:** Option A accepted by the Product Manager for the simulation data model. Each distinct exception episode receives its own `exception_id` and links to its parent `shipment_id`. This is a modelling decision for the portfolio dataset, not confirmation of Northstar's source-system structure.

### Practical implications
- A shipment with a carrier delay and a separate data discrepancy can have two exception rows, even if both are open at the same time.
- A single exception that receives several late or conflicting status updates remains one episode; those observations are stored as separate `system_updates` records.
- If an issue is resolved and later materially recurs, create a new exception episode and link it to the earlier one through `related_exception_id` when the relationship is supported.
- Ticket lifecycle and exception lifecycle are distinct. Closing a ticket does not prove that the shipment issue is resolved; an exception can remain open or require a new ticket.
- KPI denominators must state whether they count shipments, exception episodes or tickets. Never interchange these units.

### Illustrative example (synthetic design example only)
Shipment `SHP-00042` has exception `EXC-00081` for a warehouse departure delay. Later, after that episode is resolved, a separate delivery failure is detected and recorded as `EXC-00107`, linked to the same shipment. The shipment count is one; the exception episode count is two. The IDs and scenario are illustrative, not customer records.

### Review outcome and remaining caveats
The one-to-many shipment-to-exception relationship is accepted for synthetic modelling. The exact source-system representation, episode resolution rule, and ticket-to-exception cardinality remain validation questions. Do not assume one ticket per exception. The model includes an exception lifecycle history entity to preserve episode state transitions independently of ticket status.
