# User personas and current/future journeys

Status: discovery-derived persona hypotheses and proposed journeys, not validated UX designs. Use existing evidence and customer feedback only.

| Persona | Priority | Goal | Pain | Needed capability |
|---|---|---|---|---|
| Operations Coordinator | Primary | Verify shipment exception quickly | Repeated system lookups, conflicting records, waiting | Unified search/workspace, provenance, conflicts, optional summary and private save/resume (Should) |
| Inventory Planner | Primary | Identify disruption/stock risk early | Fragmented status, late signals, uncertain stock | Direct SKU/location stock search, evidence-backed rules-based store shortage alerts, transferable stock comparison and source/quantity recommendation, receipt confirmation updates and source visibility |
| Operations Manager | Secondary | Prioritise and oversee cases | Inconsistent urgency, ownership and gaps | Explainable alert severity and confidence, evidence |
| Customer Service Agent | Secondary | Communicate verified status | Uncertain status and repeated follow-ups | Permission-scoped workspace and evidence |
| System Administrator | Supporting | Securely administer source and access | Integration and tenant boundary complexity | RBAC, source health, configuration and audit |

| Journey stage | As-is investigation | Proposed future journey |
|---|---|---|
| Discover | Customer complaint, store report or operational signal | Search authorised shipment, exception, ticket, SKU or location ID, or receive in-app rules-based alert |
| Gather | Check TMS, WMS, carrier, ticket and inventory system separately | Review unified linked records with provenance |
| Verify | Compare updates manually or contact third party | See conflicts, field authority and missing/stale data; request human confirmation when unresolved |
| Understand | Manually synthesize and write findings | Inspect grounded AI summary if enabled, or deterministic workspace |
| Decide | Prioritise, escalate and decide using available evidence | Human decides under existing policy; severity and confidence distinct; inspect evidence-backed transfer recommendation for shortage, if verified |
| Pause / resume | Wait for external evidence and repeat lookup when interrupted | If CR-004 enabled, save private context and unresolved checks; resume with refreshed evidence and current permissions |
| Follow through | Record actions or send communication in existing system | Verify receipt notifications where relevant; record outcome in existing system; Atlas remains read-only |

Validate task frequency, exact roles, access boundaries, alerts, escalation and accessibility with representative users. No invented user interview evidence. See [PRD](../../docs/prd/PRD.md).
