# UX-001: Product design brief and task flows

Date: 2026-12-21. Status: overall design direction approved by PM and reviewed by simulated VP for technical discovery (D-24); not customer/user validated. Simulated UX lead: Emily Rodriguez. Product owner: Awunti Elan. PRD v1.4 (CR-001, CR-002, CR-003, CR-004) authorised for design/discovery only. No new operational data, no actual user interviews, no build commitment.

## Objective

Help operations staff establish a defensible picture of a shipment/disruption with fewer manual source lookups, recognise conflicting or missing evidence, and decide what to do in the customer's existing system. Improve early risk visibility for inventory planners, without automating consequential decisions.

## Design principles

1. Evidence before interpretation: original value, source, record reference, event/retrieval timestamps and freshness where available.
2. Missing, stale, unavailable, not applicable and conflicting are different states; never treat unknown as current or zero.
3. Human decisions stay in existing operational systems. Atlas remains read-only to source systems.
4. Risk alerts are rule-based estimates, not predictive ML; confirmed replacement receipt notifications are separate operational updates. Severity and confidence are separately labelled.
5. The assistant is optional and subordinate to the evidence; citations inspectable and failure does not block the workflow.
6. Tenant/role access enforced everywhere; navigation and content are scoped to authorised workspace. User-facing no-access states must not expose record existence.
7. Design desktop-first as a workflow hypothesis, with keyboard support, readable contrast and reflow; confirm real device needs with users.

## Information architecture (D-23 navigation approved)

Primary operations navigation: Search, Investigations, Alerts. Six functional views retained. From Search or Alerts open the linked workspace; inspection of evidence comparison, receipt details and alternative-stock recommendation is contextual with return path and retained evidence context, not six mandatory top-level pages. My investigations lives in Investigations if CR-004 enabled. Administration is a distinct permission-scoped section for entitled administrators. Keep generic unavailable/no-access state and test the simplified journeys.

| Entry / screen | Primary persona | Purpose | Requirements |
|---|---|---|---|
| Search | Operations Coordinator, Inventory Planner, Customer Service Agent | Find authorised shipment, exception, ticket, product/SKU or store/warehouse stock records by ID | FR-001–003, FR-012 |
| Investigation workspace | Operations Coordinator, Inventory Planner | Linked episodes; TMS transport plan, carrier tracking events and WMS observations; or selected SKU/location inventory evidence; status, freshness and uncertainty | FR-003–007, FR-012 |
| My investigations / save progress (Should) | Operations Coordinator, Inventory Planner | Save permitted minimal private draft context, resume under current access and refreshed evidence; optional notes per policy | FR-003, FR-004–007, FR-010, FR-012 |
| Evidence detail/comparison | Operations Coordinator, Inventory Planner | Inspect records, compare comparable observations and authority rule | FR-004–007, FR-012 |
| Optional summary panel | Operations Coordinator | Inspect cited AI synthesis or continue manually | FR-008–009, FR-012 |
| Alerts | Inventory Planner, Operations Manager | See entitled rule-triggered risk items, including store shortage, and separately review replacement receipt notifications | FR-010–012 |
| Alert details | Inventory Planner | Understand trigger, rule, severity, confidence and missing inputs, or verify replacement origin/destination, requested vs received quantities and receipt evidence | FR-004–007, FR-010–012 |
| Alternative stock comparison | Inventory Planner | View authorised current observations, as-of transferable quantity and evidence-backed source/quantity recommendation, or unknown if unverified | FR-002–007, FR-010, FR-012 |
| Administration / source health | System Administrator | Inspect permitted connector/retrieval status, event freshness, access/audit and rule/version context | FR-001, FR-004–005, FR-007, FR-012 |

Role-to-screen mapping is a design hypothesis, not a permissions matrix. Authorisation model, user identity, source configuration workflows, rules administration and ownership require customer/engineering/security decisions. Do not design any source-system write or autonomous intervention.

## Flow A: Investigate shipment exception (Operations Coordinator)

1. Search by existing ID and identify record type; if ambiguous, choose the authorised matching record.
2. Open linked investigation workspace. Select the relevant exception episode if several exist.
3. Open Shipment tracking to inspect TMS plan, carrier portal/feed status, tracking reference, last reported location, scan events, reported ETA and relevant warehouse events where supplied. Inspect source freshness and relevant evidence. If missing/unavailable/stale, identify exactly what is unknown and where to verify.
4. Start from the discrepancy-first view (Option B); if a material issue is shown, open detailed source comparison (Option A). All evidence and Timeline remain accessible. Inspect both values, context/timestamps and applicable versioned authority rule (if one exists); no rule or invalid evidence means unresolved.
5. If enabled, inspect optional AI summary and its references; if unavailable or unsupported, continue using evidence.
6. Make a human decision using approved customer policy. Any operational action, ticket closure or contact occurs in the user's existing system, not Atlas.

If interrupted and CR-004 enabled, explicitly save a private draft (minimal linked references, selected view, unresolved checks, optional user notes only if permitted). Resume from My investigations after access checks and refresh; saved metadata not current evidence. No source writes or assignment.

Alternate paths: no permitted match (generic response); several episode links; missing link; source outage; unknown timestamp; unapproved authority rule; optional summary timeout or revoked reference access.

## Flow B: Search inventory and investigate proactive risk (Inventory Planner)

**Search entry:** Select Product/SKU or Store/Warehouse search, enter the authorised identifier, optionally refine by SKU/location, and open the permitted inventory evidence in the investigation workspace. Display source-defined stock quantity/units, location, timestamp and freshness where actually supplied. Distinguish missing, stale and unavailable without treating unknown as zero. No required shipment or exception link. The user can also enter from an in-app alert.

**Alert entry:**

1. Open in-app alerts filtered to authorised scope.
2. Choose a risk item using separate severity and confidence fields. Do not treat confidence as severity or as a prediction probability.
3. Inspect triggering facts, source freshness, rule name/version, and missing/contradictory inputs.
4. Open linked investigation/evidence detail; show unknown when there is insufficient evidence.
5. From a store shortage alert open Compare stock; inspect permitted donor stock observations, verified as-of transferable quantities, source/quantity recommendation and supporting rule/evidence, or missing inputs. Recheck before acting; no reservation, guarantee or source write.
6. Decide whether to investigate further or follow approved existing-system policy. For a replacement receipt notification, inspect actual destination receipt and quantities; partial or unconfirmed does not equal successful completion, and success does not automatically resolve the shortage. No automated replenishment, redirection or cancellation. Alert acknowledgement/routing/escalation policy TBD and not designed as an approved capability.

## Flow C: Supporting users
- Operations Manager: review authorised alerts, assess evidence and use customer-defined triage process.
- Customer Service Agent: locate authorised evidence and communicate from existing tools; no automatic messaging.
- System Administrator: inspect authorised connector availability, last successful retrieval and latest source event/freshness separately; inspect permission-scoped audit and applicable approved authority/rule version context. Unknown telemetry does not establish health. No cross-tenant access, credentials or configuration actions. Actual roles and policies require validation.

## Decisions for review

CR-001 search amendment approved by PM on 2026-12-22. The PM also requested explicit TMS and carrier tracking details in Screen 2; this layout correction is included under existing FR-001/003–007 and does not change the PRD scope. Awunti Elan approved the revised Screen 2 design direction and selected Option B discrepancy-first for Screen 3, keeping detailed source comparison as a drill-down. Saved investigation progress approved as CR-004 (FR-003 Should) in PRD v1.4; no shared workflow or source writes. CR-002 approved: explicit rule-based store shortage and separate stock replacement receipt notifications. Screen 4 CR-002 amendments and overall layout direction approved; Screen 5 design direction approved by PM. Screen 6 read-only source health, access/audit and authority-rule context approved by PM. Public competitor benchmark completed; revised UX-009 Option B approved by PM as CR-003. Customer rules, source evidence and technical validation pending. D-23 approved simplified navigation; evaluate impact using PX-001. Overall six-screen layout direction (including Screens 1/4) approved by PM and conditionally reviewed by simulated VP (D-24); detailed visual design and representative user testing pending. Need representative users to validate task vocabulary, episode selection, severity/confidence understanding, evidence detail and actual work environment. Confirm source/identity/alert policy with customer and technical teams. All proposed UI decisions can change following review; no additional scope beyond PRD v1.4 approved.
