# RAID Log

| ID | Type | Item | Impact | Next action | Status |
|---|---|---|---|---|---|
| R-01 | Risk | Delayed, missing or conflicting source events | Incorrect shipment interpretation | Preserve source/event/received timestamps; define field-specific authority and freshness | Open |
| R-02 | Risk | Customer integration access and vendor details unknown | Scope, feasibility and schedule uncertainty | Confirm TMS/WMS/carrier vendors, APIs, contracts and permissions | Open |
| R-03 | Risk | AI may generate unsupported conclusions | Operational harm and loss of trust | Evidence-linked output, uncertainty display, abstention and human review | Open |
| R-04 | Risk | Customer workflows may differ | Over-generalised product design | Interview two more prospects and compare workflows | Open |
| R-05 | Risk | Ticket data may not reliably link shipment, duplicate and reopen events | Invalid KPI baseline | Profile IDs, status history, reopen events and reason codes | Open |
| R-06 | Risk | Privacy, residency and retention obligations unknown | Pilot blocked or data mishandled | Security/legal review before real customer data processing | Open |
| A-01 | Assumption | Fragmented shipment evidence is a common, high-priority problem across target customers | Product relevance | Validate with additional customers | Validate |
| A-02 | Assumption | Customer-authorised source events can be accessed with sufficient freshness | Product feasibility | Technical and customer integration discovery | Validate |
| I-01 | Issue | No verified ticket-level operational baseline | KPI and business-case credibility | Request appropriately scoped ticket/event export or accept data limitation | Open |
| D-01 | Dependency | Engineering and AI/ML feasibility review | Architecture and delivery plan | Interview Engineering and AI/ML leads | Open |
| D-02 | Dependency | Security/privacy review | Data access and pilot approval | Engage Security before real data use | Open |
| D-03 | Dependency | Customer confirmation of source systems and data access | Integration design | Confirm Northstar technical environment | Open |
