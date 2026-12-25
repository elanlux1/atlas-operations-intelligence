# Decision Log

| ID | Decision | Status | Authority / rationale |
|---|---|---|---|
| D-01 | External enterprise customers first; internal adoption secondary | Decided | PM; no automatic internal expansion |
| D-02 | Discovery before MVP commitment | Completed initial product-definition gate; gaps remain | PM |
| D-03 | Read-only enterprise operational intelligence layer | MVP direction approved in simulation | PM / Sarah Mitchell |
| D-04 | Logistics/distribution customers, Northstar and Meridian scenarios | MVP direction approved; market validation pending | PM / Sarah Mitchell |
| D-05 | Five MVP capabilities; FR-008 AI summary Should; security mandatory | Approved scope in simulation | PM / Sarah Mitchell |
| D-06 | Authorised source integrations, source authority by field/event | Approach agreed; exact integrations and contracts open | Customer / Engineering |
| D-07 | AI architecture/model | Open; evaluate deterministic alternatives, grounding and retrieval | Engineering / AI |
| D-08 | KPI numerical targets | Proposed, not approved | Product / customers |
| D-09 | Internal adoption strategy | Deferred | Product |
| D-10 | Budget, production delivery schedule and full implementation | Open; D-27 bounded local demonstration only | Daniel Brooks / Engineering |
| D-11 | Use existing discovery or customer-supplied data only; no fabricated operational facts | Approved, mandatory | Awunti Elan |
| D-12 | One exception record per distinct episode linked to shipment (Option A) | Approved simulation schema | PM |
| D-13 | PRD v1.0 conditional design baseline | Approved 2026-12-21 | Awunti Elan; UX and technical discovery only, following simulated VP review. No delivery or funding approval | 
| D-14 | CR-001: Explicit SKU and location-based inventory/stock search in FR-002 | Approved 2026-12-22 | Awunti Elan; read-only, authorised sources only, design and discovery boundary retained | 
| D-15 | Local VS Code preferred for implementation; obtain explicit permission before access or build | Local permission granted D-25; bounded local build approved D-27 | Awunti Elan; no direct cloud-to-IDE access assumed | 
| D-16 | Screen 2 investigation workspace revised layout, including explicit TMS/carrier tracking | PM design direction approved | Awunti Elan; existing PRD scope, user/technical validation still pending | 
| D-17 | Option B: discrepancy-first workspace with source-first detailed evidence view | PM design direction approved | Awunti Elan; no additional FR or saved-progress approval; usability and technical validation pending | 
| D-18 | CR-002: Store shortage estimate alerts and distinct complete stock replacement receipt notifications | Approved by PM | Awunti Elan; FR-010/011, rule-based and evidence-backed only; technical/customer/VP validation pending |

| D-19 | Screen 5 risk alert and stock replacement detail design | PM design direction approved 2026-12-22 | Awunti Elan; existing FR-004–007, FR-010–012, no added scope, customer/user/technical validation pending |

| D-20 | Screen 6 read-only administration and source health design | PM design direction approved 2026-12-22 | Awunti Elan; FR-001, FR-004–005, FR-007, FR-012; no configuration writes or expanded admin scope; overall UX/user/technical validation pending |

| D-21 | CR-003: revised UX-009 alternative stock comparison, as-of transferable quantity and evidence-backed source/quantity recommendation | PM approved 2026-12-22 | Awunti Elan; FR-002/003/010, read-only deterministic decision support; no stock writes; rule/data/technical validation pending |

| D-22 | CR-004: UX-010 Option B private saved investigation progress as FR-003 Should sub-feature | PM approved 2026-12-22 | Awunti Elan; core workspace Must, minimal Atlas-owned private draft, customer privacy/technical/security validation pending; no source writes |

| D-23 | Keep six functional views with three operational navigation entries (Search, Investigations, Alerts), separate permission-scoped Administration and contextual evidence/recommendation details | PM approved 2026-12-22 | Awunti Elan; UX simplification within existing PRD v1.4, no new scope or measured benefits; overall layout sign-off and user validation pending |

| D-24 | Overall UX six-screen direction and simplified navigation approved for technical discovery | PM approved and simulated VP conditionally verified 2026-12-22 | Awunti Elan / simulated Sarah Mitchell review; PRD v1.4 unchanged; usability, source access, customer rules, technical/security and funding gates open; no implementation or deployment |

| D-25 | Local VS Code permission and reported Git setup verification | Local access permitted; clean Atlas `main` verified against upstream at `dee3538`; direct cloud-to-IDE access not established | Awunti Elan, 2026-12-22; terminal output supplied by PM; no build/deployment approval; do not touch parent portfolio or other projects |

| D-26 | Proceed with TD-001 technical discovery | PM authorised discovery execution on 2026-12-23; source audit executed, ADR-001 and BL-001 proposed | Awunti Elan; no architecture, code implementation, production access, funding or deployment approval inferred |

| D-27 | ADR-001 candidate A, BL-001 backlog and bounded local historical demonstration development | PM approved 2026-12-23 | Awunti Elan; proceed via local VS Code Codex and specialised agents, ENG-00/01 first, ENG-02 security gate before data-serving UI; no external deployment, funding, live integration or optional AI approval |

| D-28 | Task-specific commit subjects | PM requested enforcement from 2026-12-23 | One task per commit. Verify the reference and summary against staged changes. Local Git hook checks format and references. |

| D-29 | ENG-03 access review | PM approved phases 1–3 on 2026-12-23 | Assessment, permission proposal and [simulated reviews](docs/reviews/ENG-03-ACCESS.md) only. No grants or data-serving approval. |

| D-30 | ENG-03 simulated stakeholder meeting | PM approved the review on 2026-12-23 | [Meeting outcome](docs/reviews/ENG-03-ACCESS.md#d-30-simulated-stakeholder-meeting). Keep Search closed pending scoped owner decisions. |

| D-31 | Meridian historical SKU lookup for the local simulation | PM explicitly approved the D-30 request on 2026-12-23 | [Simulation scope](docs/reviews/ENG-03-ACCESS.md#d-31-local-simulation-approval). One planner, one assigned store, exact SKU, six read-only fields. No independent customer approval or deployment. |

| D-32 | ENG-03 bounded Meridian Search acceptance | PM approved on 2026-12-23 after a manual walkthrough | [D-31 scope accepted](docs/reviews/D31-DEMO.md). Begin ENG-04 planning only. No expansion of permissions or approval of the remaining Search scope. |

| D-33 | ENG-04 Meridian investigation and comparison | PM approved implementation on 2026-12-23 | [Approved scope](docs/engineering/ENG-04-PLAN.md). Extend D-31 to read and compare observations for the same SKU and assigned store using only the six approved fields. Local simulation only. |
| D-34 | ENG-04 Meridian investigation and comparison | PM accepted on 2026-12-24 | The PM confirmed they could compare observations side by side in the [local planner](docs/engineering/ENG-04-PLAN.md#pm-acceptance-exercise). D-33 scope remains unchanged. |
| D-35 | ENG-06 historical review | PM accepted on 2026-12-24 | [Planner explanations](docs/reviews/D31-DEMO.md#eng-06-historical-review) for unevaluated shortage risk, unknown receipts and unavailable transfer recommendations. Existing D-31 and D-33 access only. |
| D-36 | ENG-07 local administrator dashboard | PM approved on 2026-12-24 | [Limited scope](docs/engineering/ENG-07.md#screen-6-access-decision). One separate read-only Meridian administrator for the two historical import summaries and policy availability. No planner expansion, raw records, audit visibility, credential editing, live connections or deployment. |
| D-37 | Meridian historical demo acceptance | PM accepted on 2026-12-24 | The PM reported that all tests they ran worked and approved the [local demo](README.md#test-the-local-meridian-demo) at `a86dc71`, including the D-36 dashboard and ENG-15 handoff. Individual manual test results were unspecified. Existing access, evidence and deployment limits remain in force. |
| D-38 | Authenticated Render demonstration | PM approved on 2026-12-24 | Free hosting in Awunti’s workspace. Public HTTPS login with fresh credentials, private PostgreSQL and unchanged Meridian planner and administrator views. No other tenant, paid service or production use. |
| D-39 | Northstar Render simulation | PM approved on 2026-12-24 | Extend D-38 with separate Northstar accounts. Administrator reads six original file names, row counts and import times only. Coordinator searches by exact shipment ID at Calgary AB - DC03 only. Return ID, origin, destination, recorded status, creation time and service level. No links, values, customer references, exports or writes. Simulation only. |
| D-40 | ENG-12 private investigation saves across sign-ins | PM approved on 2026-12-25 | Awunti Elan approved the [ENG-12 plan](docs/engineering/ENG-12.md) and local engineering work on individual accounts, private drafts, retention, storage and recovery. Supersedes the D-27 draft deferral for this scope. Customer policy, security review and recovery verification remain required before enabling saves. No paid resources, deployment or source writes approved. |
| D-41 | Render guest investigations | PM approved on 2026-12-25 | Public read-only page limited to the 20 fictional records in deploy/guest.html including exception and disruption labels. No account, search, private API permissions or writes. |
| D-42 | Public guest case details | PM approved on 2026-12-25 | Publish separate read-only Render pages for the same 20 D-41 cases with linked ticket and event details, stock counts and recorded actions. Exclude personal identifiers, free-text notes, financial fields and unrelated records. No expanded private search access. |

Historical v0.1 decisions remain in Git history. Detailed analytical rules: [DR-001, DR-002, DR-003](project_workspace/13_Change_and_Decision_Records/).
