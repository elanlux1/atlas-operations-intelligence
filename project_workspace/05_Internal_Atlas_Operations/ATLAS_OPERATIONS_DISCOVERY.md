# Atlas Operations: Internal Discovery Record

**Stakeholder:** Michael Chen, Director of Operations.  
**Classification:** Internal stakeholder interview in a fictional portfolio simulation.  
**Validation:** Estimates are preliminary and not independently verified.

## Operational context
Michael described approximately 18,000 monthly shipments and an estimated 12% receiving some form of operational exception, equivalent to approximately 2,160 exceptions/month. The precise population, customer coverage and calculation basis need clarification. Not every exception requires manual investigation.

## Investigation effort examples
| Investigation type | Estimated effort |
|---|---:|
| Simple tracking check | 5 minutes |
| Carrier follow-up | 15 minutes |
| Warehouse investigation | 20 minutes |
| Conflicting information | 30+ minutes |

These are examples, not measured averages or percentile statistics.

## Exception categories mentioned
- Carrier delay
- Missing tracking update
- Warehouse delay
- Delivery failure
- Data discrepancy

Categories are not consistently applied across customers.

## Workflow and pain points described
- Shipment investigation can involve multiple operational systems.
- Ticket ownership may pass between teams.
- There is no consistently applied severity framework.
- Some employees prioritise by customer importance; others by delay duration.
- Customer Service may contact Operations after a customer complaint, before Operations has identified the delay.
- Workarounds include contacting carrier or warehouse supervisors.

## Potential internal value (hypotheses)
- Reduce time spent locating and reconciling shipment evidence.
- Improve consistency of exception categorisation.
- Make ownership and escalation clearer.
- Improve operational visibility and coordination.

Internal adoption is secondary to the external enterprise product direction and is not automatically MVP scope.

## Questions to validate
- What is the denominator and scope behind the 18,000 shipment estimate?
- Which exceptions require manual investigation and at what rate?
- Which systems are used and which integrations already exist?
- What is the actual ticket lifecycle and handoff pattern?
- How are severity, ownership and escalation decisions made?
- What are active investigation time and elapsed resolution time from system events?
- How do internal workflows differ by customer?
- Which pain points are shared with external customers?

Do not combine Atlas estimates with Northstar customer estimates. They describe different populations and have different evidence sources.
