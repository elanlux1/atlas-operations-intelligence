# Integrated UX design review (PM sign-off requested)

Date: 2026-12-22. Emily Rodriguez / Awunti Elan (simulated roles). Portfolio simulation. PRD v1.4 approved as conditional design and technical discovery baseline. This is a consolidated review of proposed screen directions, not actual user testing, detailed visual design, architecture or deployment approval.

| Screen | Purpose | Status before overall PM sign-off |
|---|---|---|
| 1 Search | Shipment/exception/ticket ID, authorised SKU/store/warehouse inventory search | CR-001 scope approved; full layout sign-off requested |
| 2 Investigation workspace | TMS, WMS, carrier tracking, linked episodes, inventory, discrepancies and timeline; optional AI | Revised direction approved; CR-004 private saved progress Should approved |
| 3 Evidence comparison | Discrepancy-first Option B with detailed source observations, authority/version and unknowns | Direction approved |
| 4 Alerts and operational updates | Rule-based risk including store shortage; separate successful/partial/unconfirmed replacement receipt updates | CR-002 requirements approved; full layout sign-off requested |
| 5 Alert and receipt details | Trigger/source evidence and destination receipt verification; shortage-linked comparison, as-of transferability and recommendations | Direction and CR-003 revised alternative-stock comparison approved |
| 6 Administration / source health | Read-only connection state, data freshness, permitted access/audit and rule context | Direction approved |

View [wireframes](LOW_FIDELITY_WIREFRAMES.md), [task flows](UX_DESIGN_BRIEF.md), [UX-009](ALTERNATIVE_STOCK_COMPARISON_PROPOSAL.md), [UX-010](SAVED_INVESTIGATION_PROGRESS_PROPOSAL.md) and [PRD v1.4](../../docs/prd/PRD.md).

## PM-approved navigation simplification (D-23)

Three primary operational entries: **Search**, **Investigations**, **Alerts**. All six functional views retained; screen 3 evidence details open contextually from workspace, screen 5 alert/receipt and alternative-stock recommendation details open from alert/workspace while retaining context, private My investigations within Investigations if enabled. Administration/source health is separate and visible only with approved role access. Keep return paths, source/authority/time context, accessibility and no existence leakage. No forced six-step journey. No change to PRD v1.4 scope or delivery approval. Awunti Elan approved the navigation design on 2026-12-22; overall Screen 1/4 layout and consolidated design direction review still pending.

Track impact via [PX-001 product risk, evaluation and growth trace register](../07_KPI_and_Analytics/PRODUCT_RISK_EVALUATION_TRACE_REGISTER.md): active time, transitions, completion, eligible adoption, trust, latency and secure scalable use. All outcomes unknown.

## Review and handover gates

- Confirm Screen 1 and Screen 4 layouts and overall six-screen direction with both approved sub-views. This does not imply customer/user validation, complete detailed visual design, actual privileges or source access.
- Preserve evidence uncertainty, authorisation, human execution, deterministic rule gating, separate actual receipt verification, private draft Should scope and source-system read-only posture. No generated operational evidence or new unapproved functionality.
- Representative user tasks, target/measurement definitions, accessibility, actual customer source contracts and rules, security/privacy/access tests, demand and donor stock/transfer policies, and feasibility remain pending. See [UX validation plan](UX_VALIDATION_PLAN.md).
- Next if PM approves direction: proceed to architecture/technical discovery led by James Carter (simulated engineering), customer source/data mapping and feasibility, Priya Sharma AI evaluation and David Wilson security review. No build/production/deployment permission; explicit PM permission for local VS Code and implementation required at later gate.
