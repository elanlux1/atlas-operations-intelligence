# PRODUCT REQUIREMENTS DOCUMENT (PRD)
## Atlas Operations Intelligence

**Document status:** Draft 0.1 | Product Discovery  
**Date:** 9 December 2026  
**Product Manager:** Awunti Elan  
**Organisation:** Atlas Logistics Technologies  
**Executive Sponsor:** Daniel Brooks, COO  
**Product Owner / Decision Authority:** Sarah Mitchell, VP of Product

---

# 1. Executive Summary

Atlas Logistics Technologies is investigating an AI-powered operational intelligence capability designed to help enterprise logistics organisations investigate shipment exceptions more efficiently.

Initial discovery indicates that logistics operations teams spend considerable time investigating shipment issues because information is distributed across Transportation Management Systems (TMS), Warehouse Management Systems (WMS), carrier portals and other operational platforms.

Information may be incomplete, delayed or inconsistent between systems. Employees must manually investigate these discrepancies before determining the actual status of a shipment.

The product discovery initiative aims to determine whether Atlas can address this problem through a consolidated operational intelligence capability.

The primary target market is external enterprise customers. Internal adoption by Atlas Operations may be considered as a secondary opportunity.

**Current product direction:** Under investigation. No MVP features or technical architecture have been approved.

# 2. Business Context

Atlas operates as a B2B SaaS provider serving logistics companies, distributors and large retailers.

Leadership has identified an opportunity to introduce AI-powered operational capabilities that could improve shipment investigation and exception management.

The initial commercial ambition includes:

- Three prospective enterprise pilot customers.
- A controlled pilot within 16 weeks.
- An initial development budget assumption of CAD $450,000.
- Five engineering resources and two AI/ML specialists.

These figures are planning assumptions, not approved commitments. Their feasibility must be assessed during discovery and technical planning.

# 3. Product Vision

Develop an enterprise operational intelligence capability that helps logistics teams establish a reliable understanding of shipment exceptions, reduce manual investigation and make better-informed operational decisions.

The product should support employees with relevant information and recommendations while preserving human oversight for consequential operational decisions.

# 4. Discovery Findings: Internal Atlas Operations

## 4.1 Internal stakeholder

**Michael Chen**  
Director of Operations, Atlas Logistics Technologies.

Purpose of interview: Understand Atlas's internal operational processes, existing limitations and opportunities for improvement.

## 4.2 Current operational environment

Atlas processes approximately 18,000 shipments monthly across three prospective pilot customers, according to preliminary internal estimates.

Approximately 12% of shipments receive some form of operational exception.

This represents an estimated 2,160 monthly exceptions.

These figures have not yet been independently validated, and not every exception necessarily requires manual investigation.

## 4.3 Identified internal problems

| Problem | Discovery finding |
|---|---|
| Manual investigation | Employees investigate shipment exceptions across multiple systems. |
| Fragmented information | Shipment information is distributed across operational platforms. |
| Inconsistent updates | Information may be delayed or inconsistent. |
| Ticket categorisation | No consistently applied exception classification framework. |
| Ownership | Some issues require multiple handoffs between employees or teams. |
| Escalation | No consistently applied severity framework. |
| Investigation effort | Some investigations require substantially more time than others. |

## 4.4 Current investigation estimates

| Investigation type | Estimated time |
|---|---:|
| Simple tracking check | 5 minutes |
| Carrier follow-up | 15 minutes |
| Warehouse investigation | 20 minutes |
| Conflicting information | 30+ minutes |

These are preliminary estimates from Operations, not measured baseline performance.

## 4.5 Internal exception categories

Atlas Operations identified five common exception categories:

1. Carrier delay.
2. Missing tracking update.
3. Warehouse delay.
4. Delivery failure.
5. Data discrepancy.

The categories are not yet consistently applied across all customers.

## 4.6 Internal operational concerns

The following areas require further investigation:

- How Atlas receives and processes shipment information.
- Which systems are currently integrated.
- How information conflicts are identified and resolved.
- How operational tickets are categorised.
- How ownership is assigned.
- How employees determine shipment severity.
- Which investigations could be simplified through better information access.

## 4.7 Potential internal benefits

If the eventual product capability addresses the same problems experienced by Atlas Operations, internal adoption could provide additional value.

Potential benefits include:

- Reduced manual investigation.
- Better access to shipment information.
- More consistent exception classification.
- Improved operational visibility.
- Reduced time spent coordinating between teams.

Internal adoption is a secondary opportunity, not a confirmed MVP requirement.

---

# 5. Discovery Findings: External Customer

## 5.1 Customer stakeholder

**Thomas Anderson**  
VP of Supply Chain Operations, Northstar Distribution.

Relationship: Prospective enterprise customer.

Purpose of interview: Understand external customer problems, operational workflows, business priorities and potential product value.

## 5.2 Customer operational environment

Northstar distributes products across Canada and the United States.

The organisation processes approximately 12,000 shipments monthly.

Its employees use multiple systems, including:

- Transportation Management System (TMS).
- Warehouse Management System (WMS).
- Carrier tracking portals.

The exact systems, integration arrangements and Atlas product modules used by Northstar remain to be confirmed.

## 5.3 Identified customer problems

| Problem | Customer discovery finding |
|---|---|
| Fragmented information | Employees switch between multiple systems. |
| Conflicting information | Different systems can report different shipment statuses. |
| Delayed updates | Some carriers provide updates less frequently than others. |
| Manual investigation | Employees manually verify shipment information. |
| Inconsistent ownership | Tickets are assigned to different operational teams. |
| Inconsistent severity | Employees prioritise shipments differently. |
| Undocumented processes | Some exceptional situations rely on individual experience and workarounds. |

## 5.4 Customer investigation workflow

Northstar described the following process:

1. Customer service or an operations coordinator identifies a shipment exception.
2. An internal ticket is created.
3. The ticket is assigned to the relevant operational team.
4. The assigned employee checks the TMS.
5. The employee checks the carrier portal.
6. Warehouse records are checked where necessary.
7. The carrier or warehouse may be contacted for clarification.
8. The findings are recorded in the ticket.
9. Customer service communicates the outcome.

The process may take between 10 and 45 minutes or longer, depending on complexity.

These figures are customer-reported estimates and require validation.

## 5.5 Customer exception ownership

| Ticket category | Primary owner |
|---|---|
| Carrier delay | Transportation team |
| Warehouse delay | Warehouse operations |
| Missing tracking | Customer service / operations |
| Delivery failure | Transportation team |
| Data discrepancy | Operations support |

Northstar does not have a consistently applied severity classification framework.

## 5.6 Customer source-of-truth model

Northstar explained that different systems are authoritative for different types of information.

| Information | Preferred source |
|---|---|
| Shipment booking | TMS |
| Physical warehouse departure | WMS |
| Carrier movement | Carrier tracking system |
| Delivery confirmation | Carrier proof of delivery |

This means there is no single universal source of truth.

Employees must consider the type of information, its source and its timestamp when resolving discrepancies.

### Customer example: Conflicting shipment status

Northstar described a shipment where:

- The TMS showed the shipment was in transit.
- The WMS indicated that it had not departed.
- The carrier portal had not received an update.

The operations coordinator contacted the warehouse supervisor, who confirmed that the shipment had departed but the WMS had not synchronised correctly.

The investigation took approximately 40 minutes.

This illustrates a potential opportunity to improve information visibility and discrepancy investigation.

## 5.7 Customer expectations

Thomas expressed interest in a capability that could:

- Help employees understand conflicting shipment information.
- Reduce manual investigation.
- Provide better visibility into shipment status.
- Help identify which shipments require attention.
- Support employees without automatically making consequential operational decisions.

These are customer-reported interests, not approved product requirements or confirmed purchasing commitments.

---

# 6. Internal vs External Discovery Comparison

| Discovery area | Atlas internal | Northstar customer |
|---|---|---|
| Fragmented information | Identified | Identified |
| Multiple systems | Identified | Identified |
| Conflicting information | Identified | Identified |
| Manual investigation | Identified | Identified |
| Ticket ownership issues | Identified | Identified |
| Severity classification | Inconsistent | Inconsistent |
| Investigation estimates | 5 to 30+ minutes | 10 to 45+ minutes |
| Alternative workarounds | Carrier and warehouse follow-ups | Direct carrier and warehouse escalation |
| Customer commercial impact | Not yet quantified | Not yet quantified |
| Willingness to pay | Not established | Not established |

### Initial product discovery conclusion

There is an emerging common problem across internal Atlas Operations and the external Northstar customer:

**Employees spend time manually investigating shipment exceptions because information is fragmented, inconsistent and difficult to verify.**

This is a promising product opportunity, but further customer research is required to establish its market importance, commercial value and priority.

---

# 7. Problem Statement

Enterprise logistics operations teams experience difficulties investigating shipment exceptions because shipment information is distributed across multiple systems.

When information is missing, delayed or inconsistent, employees must manually investigate different sources, contact carriers or warehouses, and coordinate with other operational teams.

This increases investigation effort and may delay operational decisions and customer communication.

The product opportunity is to determine how Atlas can improve shipment visibility, information reliability and exception investigation.

# 8. Preliminary Product Requirements

The following are candidate requirements derived from discovery. They are not yet approved MVP scope.

| ID | Candidate requirement | Priority |
|---|---|---|
| PR-01 | Provide employees with consolidated shipment information. | To validate |
| PR-02 | Identify conflicting shipment information across connected sources. | To validate |
| PR-03 | Display the source and timestamp of shipment information. | To validate |
| PR-04 | Highlight missing or potentially outdated information. | To validate |
| PR-05 | Help employees understand shipment discrepancies. | To validate |
| PR-06 | Support identification and prioritisation of shipment exceptions. | To validate |
| PR-07 | Provide investigation summaries and recommendations. | To validate |
| PR-08 | Preserve human approval for consequential operational decisions. | To validate |

# 9. AI Considerations and Guardrails

AI may potentially support:

- Summarising shipment information.
- Explaining conflicting updates.
- Classifying exception descriptions.
- Retrieving relevant operational information.
- Recommending investigation steps.
- Helping employees identify cases requiring attention.

However, AI must not automatically assume that one system is authoritative for every shipment attribute.

The product must distinguish between:

- Verified information.
- Conflicting information.
- Missing information.
- Outdated information.
- AI-generated interpretations or recommendations.

Consequential decisions, such as changing shipment commitments or confirming a delivery status without authoritative evidence, must remain subject to appropriate controls and human oversight.

# 10. Preliminary Success Metrics

No KPI targets have been approved yet.

| KPI | Measurement | Intended outcome |
|---|---|---|
| Average investigation time | Time from investigation start to resolution | Reduce manual investigation effort |
| Information reliability | Percentage of investigated cases where relevant information is verified against authoritative sources | Improve confidence in shipment information |
| Customer operational impact | Reduction in customer-reported investigation delays or missed service commitments | Improve customer operations |

Baseline measurements must be established before setting numerical targets.

# 11. Risks and Dependencies

| Risk | Potential impact | Required investigation |
|---|---|---|
| Poor data quality | Incorrect or misleading information | Assess data accuracy and completeness |
| Integration complexity | Delayed implementation | Review customer system integrations |
| Inconsistent timestamps | Incorrect interpretation of shipment status | Establish timestamp and freshness rules |
| AI hallucinations | Incorrect operational recommendations | Define evaluation and human-review controls |
| Customer-specific workflows | Increased scope and complexity | Compare workflows across all three prospects |
| Security and privacy | Production approval delays | Engage Security early |
| Unclear MVP scope | Budget and delivery overruns | Complete discovery before commitment |

# 12. Outstanding Discovery Questions

## External customer questions

1. How frequently do complex shipment investigations occur?
2. What is the actual financial cost of manual investigations?
3. Which shipment exceptions create the greatest business impact?
4. Which operational problems are most important to solve?
5. Would customers pay for improved shipment intelligence?
6. What integrations and data access would be required?
7. What would make customers trust and adopt the capability?

## Internal Atlas questions

1. Which existing Atlas integrations can support this capability?
2. What shipment data is already available?
3. What are the limitations of our current platform?
4. How do Atlas employees currently resolve discrepancies?
5. What internal resources would be required?
6. Can internal and external workflows share the same capability?

## Technical and security questions

1. Can we access the required shipment information reliably?
2. How frequently is the information updated?
3. How do we establish authoritative sources for individual data fields?
4. What data protection requirements apply?
5. Which functions genuinely require AI?
6. Which functions should use deterministic rules or existing software logic?

# 13. Next Steps

| Step | Activity | Expected output |
|---|---|---|
| 1 | Interview the remaining two prospective enterprise customers | Comparative customer findings |
| 2 | Observe Atlas frontline Operations employees | Actual workflow documentation |
| 3 | Map the shipment investigation process | Current-state workflow |
| 4 | Validate exception frequency and investigation effort | Baseline measurements |
| 5 | Engage Engineering and AI/ML | Technical feasibility assessment |
| 6 | Engage Security | Initial security and data assessment |
| 7 | Compare customer needs | Prioritised problem statement |
| 8 | Define and validate MVP | Approved product scope and success metrics |

# 14. Product Decision Status

**Current recommendation: Continue product discovery.**

The findings suggest a potentially valuable opportunity in shipment information visibility and exception investigation.

However, the following decisions remain open:

- Final product positioning.
- Target customer segment.
- MVP feature scope.
- Required system integrations.
- AI model and technical architecture.
- KPI targets.
- Internal adoption strategy.
- Budget and delivery commitment.

**Final product decision authority:** Sarah Mitchell, VP of Product.

**Executive investment sponsor:** Daniel Brooks, COO.

---

**Document owner:** Awunti Elan, AI Product Manager  
**Version:** 0.1  
**Status:** Discovery in progress  
**Approval:** Pending further discovery and stakeholder review.