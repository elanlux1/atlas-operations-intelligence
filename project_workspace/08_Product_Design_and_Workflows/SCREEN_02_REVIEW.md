# UX-004: Screen 2 investigation workspace review

Status: Awunti Elan approved the revised Screen 2 design direction, including the explicit TMS and carrier tracking details. Not user tested. PRD v1.1 design baseline (FR-001–009, FR-012). No fabricated records, metrics or customer data. No implementation.

## Proposed layout

Header: authorised record type and ID; shipment/exception/ticket or SKU/location context. Episode selector only where meaningful; no assumed link to an exception.

Evidence navigation: Discrepancies (default) / All evidence / Timeline / Shipment tracking / Inventory (where applicable) / Linked records. Option B selected by PM during Screen 3 review; underlying source-first comparison remains inspectable. Inventory result shows SKU, location, stock measure, units and timestamps where available. Shipment results show linked shipment, distinct exception episodes, ticket references and source evidence where available. User can inspect original source record and see event and ingestion times; no combined authoritative status unless customer-approved field rule supports it.

## Shipment tracking (explicit design correction requested by PM)

TMS and carrier portal were named as information sources in the earlier design, but the tracking details and timeline were not explicit. This is a UX correction within FR-001, FR-003–007 and FR-012, not a new integration commitment or PRD version.

| Source section | Display fields if authorised and supplied | Purpose |
|---|---|---|
| TMS | Shipment/booking reference, planned origin/destination, planned pickup/delivery times, scheduled or TMS-reported ETA, TMS status, assigned carrier | Understand the transport plan and TMS-reported status |
| Carrier portal/feed | Carrier identity and tracking reference, carrier-reported tracking status, last reported location, last tracking/scan event time, carrier-reported ETA, delivery confirmation/proof reference if supplied | Understand observed movement and most recent carrier information |
| WMS | Warehouse/location reference, warehouse-reported preparation/dispatch or receipt event, relevant stock/handling evidence if applicable | Verify available warehouse observations |
| Tracking timeline | Source, event type, source event timestamp, recorded location if present, retrieval/ingestion time, freshness, source record reference | Trace available shipment events chronologically; disclose missing or unknown times and do not infer missing milestones |

TMS planned ETA and carrier-reported ETA stay separate; compare equivalent field semantics/time contexts only. Display approved field authority if applicable, never treat a stale last location as current. An authorised source-record link may be displayed only if actually supplied and permission-checked; no assumed carrier portal URL or independent web scraping. Exact field availability, connector access, time zones, event semantics and link permissions must be validated with customers and engineering. All labels above are design fields, not fabricated facts. No live tracking connection exists.

Primary evidence area: information requiring attention first (conflicts, missing/stale, unresolved authority), with all source values, individual source availability and freshness, and link quality inspectable. Not evaluated is not equivalent to no issues. Evidence comparison opens screen 3, preserving both original observations. Missing quantity never treated as zero; on-hand/available/reserved keep distinct meanings.

Side panel: Optional AI summary (FR-008 Should, FR-009 mandatory if enabled). Concise confirmed facts, conflicts and unknowns with inspectable references. No suggestion or claim of root cause without evidence; no unsupported conclusion. If unavailable, the evidence workspace continues.

Footer: user makes operational decisions using existing authorised systems and policy. No autonomous action, record edits, automated replenishment, ticket closure or redirection.

## Review criteria

- Operations Coordinator and Inventory Planner can identify the selected record/episode or SKU/location.
- They can distinguish recorded facts, source freshness and data gaps, and inspect evidence.
- They can identify the TMS transport plan and carrier-reported tracking observations, inspect the event timeline, distinguish planned from reported times/status, and recognise missing or stale tracking information.
- They can proceed without AI, verify any generated material claim when AI is enabled, and avoid inferring unsupported stock or shipment status.
- Permissions apply to every record, reference and view; exact role matrix remains to be validated.

Proposed tabs and page layout are design decisions to review. Engineering feasibility, source access, user testing and customer-confirmed rules remain open. No user test has been executed.

**PM decision:** Revised Screen 2 design direction approved in the simulation. No implementation approval or customer validation inferred. Screen 3 evidence comparison next.
