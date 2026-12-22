# UX-004: Screen 2 investigation workspace review

Status: Emily Rodriguez (simulated UX lead) proposes design for PM review. Not approved or user tested. PRD v1.1 design baseline (FR-003–009, FR-012; FR-002 entries). No fabricated records, metrics or customer data. No implementation.

## Proposed layout

Header: authorised record type and ID; shipment/exception/ticket or SKU/location context. Episode selector only where meaningful; no assumed link to an exception.

Evidence navigation: Overview / Timeline / Evidence / Linked records. Inventory result shows SKU, location, stock measure, units and timestamps where available. Shipment results show linked shipment, distinct exception episodes, ticket references and source evidence where available. User can inspect original source record and see event and ingestion times; no combined authoritative status unless customer-approved field rule supports it.

Primary evidence area: source values, individual source availability and freshness, missing/unknown/discrepancy indicators, link quality. Evidence comparison opens screen 3, preserving both original observations. Missing quantity never treated as zero; on-hand/available/reserved keep distinct meanings.

Side panel: Optional AI summary (FR-008 Should, FR-009 mandatory if enabled). Concise confirmed facts, conflicts and unknowns with inspectable references. No suggestion or claim of root cause without evidence; no unsupported conclusion. If unavailable, the evidence workspace continues.

Footer: user makes operational decisions using existing authorised systems and policy. No autonomous action, record edits, automated replenishment, ticket closure or redirection.

## Review criteria

- Operations Coordinator and Inventory Planner can identify the selected record/episode or SKU/location.
- They can distinguish recorded facts, source freshness and data gaps, and inspect evidence.
- They can proceed without AI, verify any generated material claim when AI is enabled, and avoid inferring unsupported stock or shipment status.
- Permissions apply to every record, reference and view; exact role matrix remains to be validated.

Proposed tabs and page layout are design decisions to review. Engineering feasibility, source access, user testing and customer-confirmed rules remain open. No user test has been executed.

**PM review requested:** accept layout as design direction, or identify omissions/changes. Screen 3 evidence comparison next.
