# UX-002: Low-fidelity wireframes

Status: overall six-screen direction approved by PM and reviewed by simulated VP (D-24) on 2026-12-22; conditional technical discovery only. Updated minor presentation clarifications within PRD v1.4. These are schematic text wireframes, not implemented screens. Labels represent UI fields only, not invented operational values, records or alerts. Empty/no-record state is shown when source data is not supplied. No generated operational data, no assumption of customer system access.

## Approved primary navigation (D-23)

Operational navigation contains Search, Investigations, Alerts. Screen 3 and Screen 5 show contextual details, not required top-level steps. My investigations (Should) is inside Investigations; Administration is separate for authorised roles only. Retain all six functional views and permission-scoped context/return paths. No new PRD scope.

## Screen 1: Search (layout direction approved)

```text
+------------------------------------------------------------------+
| ATLAS     Search      Investigations     Alerts      [User]       |
+------------------------------------------------------------------+
| Find an operational record                                       |
| [Record type: Shipment / Exception / Ticket / SKU / Location]    |
| [Identifier]       [Optional SKU or store/warehouse filter]     |
| [Search]                                                         |
|                                                                  |
| Results (authorised records only)                                |
| +----------------------------------------------------------------+
| | Record type | Identifier | Episode or SKU/location | Open     |
| | Search to find a record.                                       |
| | Inventory match: SKU / location / stock measure / qty / units  |
| | Source reference / event time / freshness (if supplied)         |
| +----------------------------------------------------------------+
| No accessible match? Check identifier or contact your admin.      |
+------------------------------------------------------------------+
```
FR-001–003, FR-012. Search does not expose an unauthorised record's existence. User may choose among authorised ambiguous matches. SKU ID and store/warehouse ID search return permitted existing stock records, with source-defined stock measure, units, source, timestamp and freshness where supplied. Missing stock is unknown, not zero. No new record creation.

## Screen 2: Investigation workspace (revised direction approved by PM)

```text
+------------------------------------------------------------------+
| ATLAS     Search      Investigations     Alerts      [User]       |
+------------------------------------------------------------------+
| < Back to originating view          Investigation                           |
| Record ID / SKU and location     Episode [select if applicable]  |
| Source availability [individual source status]                   |
| Discrepancies (default) | All evidence | Timeline | Tracking     |
| Inventory (where applicable) | Linked records                   |
+--------------------------------------------+---------------------+
| EVIDENCE                                   | INVESTIGATION       |
| Source | Value | Event time | Freshness    | SUMMARY (optional)  |
| [Authorised source facts when available]   | [Generate summary]  |
|                                            | Facts / conflicts   |
| Shipment tracking (authorised fields)      | / unknowns          |
| TMS: booking, route, planned dates, ETA     |                     |
| Carrier: tracking ref, status, last scan   |                     |
| Carrier: last reported location, ETA      |                     |
| WMS: dispatch/receipt observation         |                     |
| Timeline: source, event, time, location   |                     |
| Linked records / event chronology         |                     |
| [Shipment, exception, ticket, events]     | [Evidence links]    |
| [Inventory quantity/units if supplied]    |                     |
|                                            |                     |
| Missing / stale / conflict indicators      | Available only if   |
| [Inspect source evidence]                  | enabled/authorised  |
+--------------------------------------------+---------------------+
| Review evidence and continue in existing operational system.      |
+------------------------------------------------------------------+
```
FR-001–009, FR-012. PM correction: explicitly display TMS plan and carrier portal/feed tracking evidence, not just source availability. Show original references, timestamps and freshness where supplied; planned and reported times remain separate; no inferred movement or fabricated tracking. Timestamp semantics explicitly labelled. Missing links remain missing; SKU/location result may have no shipment or exception link. Display only source-defined stock quantities/units; do not treat on-hand, available and reserved as equivalent. Unavailable sources display last-known evidence if authorised and clearly stale. Summary is Should, can be hidden when disabled. User continues without AI. Return to originating Search, Alerts or permitted My investigations context; re-authorise and show a generic safe state if access changed.

### Screen 2 sub-view: My investigations / Save progress (CR-004 Should)

```text
+------------------------------------------------------------------+
| < Back to workspace          Save progress (private draft)        |
| Linked record/episode/alert [authorised reference]                |
| Selected view and unresolved checks [when supplied]               |
| Optional user notes [only if policy permits; unverified]          |
| [Save progress]  [Actual save/unsaved/failure state]              |
+------------------------------------------------------------------+
| My investigations                                                |
| [Authorised own drafts] | Last saved | [Resume] [Delete if allowed]|
| Resume: re-authorise and refresh evidence; show changed/gaps      |
+------------------------------------------------------------------+
```

No source writes, shared assignment or case creation; draft state distinct from official status. Revalidate permission on list/resume/delete and revoke access; stale recommendations invalidated. Core workspace usable without saved drafts. [UX-010](SAVED_INVESTIGATION_PROGRESS_PROPOSAL.md).

## Screen 3: Discrepancy-first with detailed evidence comparison (Option B approved)

Default: information requiring attention (conflicts, missing/stale data, unresolved authority). Select an available issue to open the full source comparison below; All evidence and Timeline remain accessible. No evaluated source inputs means Not evaluated, not a confirmed issue-free state. Private saved investigation progress is approved as FR-003 Should sub-feature (CR-004), with customer/security policy and feasibility pending.


```text
+------------------------------------------------------------------+
| < Back to investigation        Evidence details                  |
+------------------------------------------------------------------+
| Field / event [from selected observation]                         |
+-------------------------------+----------------------------------+
| SOURCE OBSERVATION A          | SOURCE OBSERVATION B             |
| Original value                | Original value                   |
| Source and record reference   | Source and record reference      |
| Event time / ingestion time   | Event time / ingestion time      |
| Freshness / availability      | Freshness / availability         |
+-------------------------------+----------------------------------+
| Comparison status [rule outcome / insufficient evidence]         |
| Reason [approved rule if available]                              |
| Preferred source [applicable rule only; otherwise unresolved]    |
| Rule version [if available]                                      |
| Missing evidence [what is unknown]                               |
+------------------------------------------------------------------+
```
FR-004–007, FR-009, FR-012. A/B labels are layout placeholders, not actual source facts. Display all relevant authorised observations (TMS/WMS/carrier portal or inventory sources). Compare only equivalent fields, event meanings, units, entity/location and time context. Distinguish consistent, conflict, not comparable and insufficient evidence; field-specific approved rule/version or unresolved. No automatic overwrite. Retain all visible conflicting evidence, explicit uncertainty and permissions. [Screen 3 review](SCREEN_03_REVIEW.md).

## Screen 4: Alerts and operational updates (layout direction and CR-002 approved)

```text
+------------------------------------------------------------------+
| ATLAS     Search      Investigations     Alerts      [User]       |
+------------------------------------------------------------------+
| [Risk alerts] [Stock replacement updates]                        |
| [Filter: severity] [Filter: confidence] [Filter: authorised scope]|
|                                                                  |
| [Rule] | [Linked record] | [Detected] | [Severity] | [Confidence]|
| [State: not evaluated / limited coverage / no accessible alerts] |
| [Evaluated no-match only for verified authorised scope]           |
| Receipt view: SKU | Origin/destination | Requested/received qty   |
| [Actual receipt timestamp/status if supplied] [Source evidence]  |
| [Open alert when available]                                       |
+------------------------------------------------------------------+
```
FR-010–012. Separate filters are proposed interaction design; labels and routing require customer review. No synthetic alert count or prediction. Estimated store shortage uses authorised store/SKU stock and demand/requirements with approved deterministic horizon/rule; no inferred data. A separate stock replacement update view shows SKU, source warehouse/alternative store, destination, requested/received quantity, destination receipt time/status and evidence where supplied. Confirmed complete, partial and unconfirmed are distinct. Empty state is not a guarantee of no operational risk.

## Screen 5: Risk alert and replacement detail (PM design direction approved)

```text
+------------------------------------------------------------------+
| < Back to alerts               Risk alert                        |
+------------------------------------------------------------------+
| [Rule name and version]              Detected [time if available]|
| Severity: [assessed impact/urgency]  Confidence: [evidence quality]|
+------------------------------------------------------------------+
| TRIGGERING EVIDENCE                                              |
| [Authorised input observations and source references]            |
| Freshness / missing or conflicting critical inputs               |
| Why this rule triggered                                          |
| [Open linked investigation / inspect evidence]                    |
+------------------------------------------------------------------+
| Decide next steps using existing customer policy and tools.       |
| Atlas does not perform operational interventions.                 |
+------------------------------------------------------------------+
```
For store shortage, include eligible input facts, units, estimate and rule-defined horizon, not invented or observed shortage. Stock replacement detail: origin and destination, SKU, requested and received quantities/units, actual destination receipt evidence/time and completion status. Carrier delivery alone does not establish complete stock receipt. FR-004–007, FR-010–012. Rules-based trigger only. No made-up probabilities. Insufficient evidence must not be presented as confirmed risk. Acknowledgement/escalation workflow not approved; email remains Should subject to customer/privacy policy, not a committed channel implementation.

### Screen 5 sub-view: Alternative stock comparison (UX-009 / CR-003 approved)

```text
+------------------------------------------------------------------+
| < Back to shortage     Compare stock                              |
| [Destination/SKU] [Shortage units/horizon] [Evaluation time]       |
| Recommended source/quantity/coverage [if verified]                |
| [Rule/version, reason, evidence, as-of]                            |
| [Unknown/no verified recommendation when evidence insufficient]   |
| Filter: All permitted locations | Warehouse | Store               |
| Location | Measure/units | Transferable | Freshness | Evidence   |
| [Existing authorised records only]                               |
+------------------------------------------------------------------+
| Inspect inputs and recheck before acting in existing customer tool |
+------------------------------------------------------------------+
```

Show source-reported or approved-rule calculated transferable quantity and compatible recommendation only when evidence supports it. Keep donor protection/commitments, eligibility, dispatch constraints, quantity caps and timestamps inspectable; suppress stale/conflicting suggestions. No source writes, reservations, transfer or guaranteed delivery. See [UX-009](ALTERNATIVE_STOCK_COMPARISON_PROPOSAL.md).

## Screen 6: Administration / source health (PM design direction approved)

```text
+------------------------------------------------------------------+
| ATLAS                    [Permission-scoped administration]      |
+------------------------------------------------------------------+
| Source health | Access and audit | Authority rules               |
+------------------------------------------------------------------+
| Source | Retrieval state | Last success | Event time | Freshness |
| [Authorised configured source health, when available]            |
| Missing telemetry: not evaluated                                 |
| [Permitted sanitised issue context, when available]               |
+------------------------------------------------------------------+
| Access/audit: permitted role, tenant and audit context            |
| Authority rules: applicable rule, version and freshness policy    |
| [Only authorised evidence, no editable settings or secrets]      |
+------------------------------------------------------------------+
```
FR-001, FR-004–005, FR-007, FR-012; NFR-011–019, NFR-024, NFR-027. Connection/retrieval status and event freshness are separate. No inferred source inventory, health, rules or permissions; missing telemetry is unknown. Show only authorised metadata and redacted errors. No credential display, cross-tenant access or new configuration management commitment. [Screen 6 review](SCREEN_06_REVIEW.md).

## Cross-screen design states

| State | Expected presentation |
|---|---|
| Loading | Clear progress with keyboard-friendly focus; do not imply source completeness |
| No accessible match | Generic message, no record existence leakage |
| Multiple authorised matches | Distinguish record types and select episode |
| Missing value or link | Missing / unknown; no guessed value, no zero substitution |
| Stale value | Last known value with timestamp and stale label |
| Unavailable connector | Source unavailable, other evidence still accessible |
| Unknown event timestamp | Unknown freshness; no current status implied |
| Conflict | Preserve comparable source observations, timestamps and reason |
| No approved authority rule | Unresolved; do not assert which value is correct |
| AI disabled / failed | Hide or explain summary unavailability; evidence workflow remains available |
| Revoked permissions | Generic denial and no restricted references, including cached outputs |
| Alerts empty | No authorised alerts shown; not confirmation of no risk |

Test keyboard traversal, visible focus, meaningful labels, colour-independent states, accessibility and responsive behaviour. Proposed design is not user-tested and does not establish feasibility. See UX validation plan.
