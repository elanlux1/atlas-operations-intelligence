# UX-008: Screen 6 administration and source health

Status: PM Awunti Elan approved the Screen 6 supporting design direction on 2026-12-22 under PRD v1.2, proposed by Emily Rodriguez (simulated UX lead). Screen 5 direction approved. No operational telemetry, configuration, access records, credentials or customer rules generated. This design does not establish that any source is connected, that any user has a particular permission, or that administration implementation is approved.

## Purpose

Help authorised system administrators diagnose source availability, information freshness and access or rule context without altering source systems or exposing sensitive data.

## Proposed read-only views

| View | Fields and behaviour |
|---|---|
| Source health | Authorised source name/type (TMS, WMS, carrier portal/feed, store inventory, ticketing where configured and permitted); connection/retrieval state; last successful retrieval; last source event timestamp and applicable freshness assessment; sanitised error/issue indicator and reference where available. |
| Access and audit | Current authorised workspace/scope and role context; permission-scoped audit events (actor where permitted, tenant, time, event type); no credential/token display, cross-tenant activity or user-management actions. |
| Authority rules | Applicable approved field/event-specific source authority rules and version; available freshness thresholds and alert/receipt rule versions where authorised; unresolved/no approved rule when none exists. Read-only inspection; no rule edits assumed. |

These are conceptual groups, not an actual connector inventory, policy or audit report. Source health is distinct from freshness: successful retrieval may return stale or incomplete evidence. Show event and retrieval time separately with source and timezone semantics; actual freshness follows customer-approved limits. Missing telemetry means not evaluated/unknown, not healthy or failed. A known connector failure is reported only when supported by telemetry; other authorised evidence remains accessible with any stale label. No secret values or raw sensitive errors.

## Review and validation

- Administrator can identify whether the issue is connection/retrieval failure, stale information or unavailable evidence, and distinguish them from unknown state.
- Administrator can inspect permitted role, audit and rule/version context without inferring access or authority when unavailable.
- Other users see only authorised source-health indicators relevant to their workflow; no unauthorised record or connector existence exposed.
- Customer, engineering and security must validate source contracts, telemetry, freshness and role policies, audit redaction/retention, rule ownership and support process.
- Connection settings, credential rotation actions, user provisioning, rule editing and any additional management workflows are not approved UX scope. No source writes or autonomous interventions.

Traceability: FR-001, FR-004–005, FR-007, FR-012; NFR-011–019, NFR-024, NFR-027. Existing reliability and security scope only. PM design direction approved; representative user validation, overall formal design sign-off and technical feasibility remain pending.
