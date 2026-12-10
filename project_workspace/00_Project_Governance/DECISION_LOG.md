# Project Decision Log

| ID | Direction / decision | Status | Rationale / evidence |
|---|---|---|---|
| PD-001 | External enterprise customers are primary; internal Atlas reuse is secondary | Working product direction | Keep commercial discovery primary; do not silently expand MVP with internal-only needs |
| PD-002 | Continue discovery before approving MVP | Current direction | Only one prospective external customer interviewed; baseline and commercial evidence incomplete |
| PD-003 | Source authority must be field/event-specific, not universal | Discovery principle | Northstar described TMS for booking, WMS for physical departure, carrier tracking for movement and proof of delivery for delivery confirmation |
| PD-004 | Separate active investigation time from elapsed waiting time | Measurement principle | Carrier/warehouse waiting may add 1–3+ hours without representing active labour |
| PD-005 | Label all generated operational records as synthetic | Data governance rule | Prevent sample data being mistaken for customer production data |
| PD-006 | Treat Northstar volumes, time and labour-cost figures as stakeholder estimates | Evidence rule | No production ticket export or independent validation is available |
| PD-007 | Do not use 100 reopened cases × 15 minutes as a baseline | Evidence rule | This was a hypothetical exercise input, not customer evidence |
| PD-008 | Do not treat 72%, 25-to-5-minute or 30%-to-80% ideas as approved KPI targets | KPI governance | Illustrative brainstorming only; metric definitions and baselines remain open |

No MVP, architecture, KPI target, budget or pilot commitment is approved. Product decision authority in the simulation remains Sarah Mitchell, VP Product.

| PD-009 | Model each distinct exception episode as a separate exception record linked to one shipment; allow multiple episodes per shipment | Accepted for simulation schema | Product Manager approved option A. Supports separate issue episodes, recurrence analysis and accurate shipment-versus-exception denominators. Source-system episode semantics remain unvalidated. |
