# Northstar Distribution: Customer Profile and Discovery Record

**Status:** Prospective customer in a fictional portfolio simulation.  
**Interview participant:** Thomas Anderson, VP Supply Chain Operations.  
**Evidence sources:** SRC-002 qualitative discovery; SRC-003 simulated follow-up estimates.  
**Validation:** No production exports, live customer relationship, commercial commitment or verified integration access.

## Organisation context
Northstar distributes across Canada and the United States. The stakeholder estimated approximately 12,000 shipments/month. Northstar uses a TMS, WMS and carrier portals. Exact vendor names, versions, ticketing platform, Atlas modules, APIs, contracts and data permissions are unknown.

## Reported operational estimates
| Measure | Estimate | Evidence caveat |
|---|---:|---|
| Shipments/month | 12,000 | Customer-reported simulation estimate |
| Exceptions/month | 1,000 | Customer-reported simulation estimate |
| Manual investigations/month | 400 | Customer-reported simulation estimate |
| Average active investigation effort | 22 min/case | Customer-reported estimate; not telemetry |
| Complex investigation | 45+ min | Customer-reported estimate |
| Additional carrier/warehouse waiting | 1–3+ hours | Elapsed waiting estimate, not active labour |
| Regular contributing employees | About 8 | Estimate across Operations and Customer Service |
| Fully loaded labour cost | CAD $38/hour | Stakeholder estimate; Finance validation required |
| Proactive communication | About 30% of relevant exceptions | Communication estimate only; not pre-inquiry resolution |

## Workflow described
1. Customer Service or an Operations coordinator identifies an exception.
2. A ticket is created and assigned to a team.
3. The assigned employee checks the TMS and carrier portal; warehouse records are checked where needed.
4. Carrier or warehouse contacts may be asked to clarify discrepancies.
5. Findings are recorded in the ticket.
6. Customer Service communicates the outcome.

## Exception categories and typical owners
| Category | Owner described |
|---|---|
| Carrier delay | Transportation |
| Warehouse delay | Warehouse Operations |
| Missing tracking | Customer Service / Operations |
| Delivery failure | Transportation |
| Data discrepancy | Operations Support |

Severity classification is not consistently applied, according to the stakeholder. Reopen reasons are not consistently categorised.

## Field-specific source authority described
| Fact | Source described as authoritative |
|---|---|
| Shipment booking | TMS |
| Physical warehouse departure | WMS |
| Carrier movement | Carrier tracking system |
| Delivery confirmation | Carrier proof of delivery |

Do not infer a universal source of truth. Authority must be evaluated per field/event and include timestamps and freshness.

## Discovery example
TMS showed in transit; WMS showed not departed; carrier portal had no update. A warehouse supervisor confirmed departure but WMS synchronisation was delayed. The stakeholder estimated approximately 40 minutes to investigate. This is an interview example, not a system-recorded case.

## Customer interest (not commitment)
Thomas expressed interest in helping employees understand conflicting updates, reducing manual investigation, improving shipment visibility and identifying cases needing attention. He expects human review for consequential decisions. This does not constitute a purchase commitment or approved requirement.

## Derived workload
400 investigations × 22 minutes = 8,800 minutes = 146.7 active investigation hours/month. At the estimated CAD $38/hour this equals approximately CAD $5,573/month of labour-capacity equivalent. This is not cash savings and depends on unverified estimates.

## Open questions
- Exact TMS, WMS, carrier portals and ticketing system?
- Can ticket IDs link to shipment IDs and duplicate tickets?
- Is status history/event audit data exportable?
- What constitutes a reopen and what are the root causes?
- Can active work intervals be distinguished from waiting?
- What fields/events and timestamps are available through authorised APIs?
- What are the customer-specific severity and escalation rules?
- Which exceptions create greatest financial or SLA impact?
- Who owns budget and what willingness to pay exists?
- What security, privacy, residency and retention requirements apply?

## Evidence restrictions
All figures above are simulated customer-reported estimates. Do not treat them as production data or use them as verified KPI baselines. Unknown fields remain TBD. Any future generated records must be explicitly labelled synthetic.
