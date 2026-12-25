# Atlas Operations Intelligence

AI Product Management portfolio simulation for secure, evidence-based logistics investigation and proactive risk identification. Atlas, Northstar, Meridian and all stakeholders are fictional. No live customer, deployment or business outcomes are claimed.

| Item | Status |
|---|---|
| Phase | [D-40](docs/engineering/ENG-12.md) approves local work on private investigation saves, with activation pending review. D-27: architecture A, backlog and bounded historical local development approved; D-32 [bounded Meridian Search](docs/reviews/D31-DEMO.md) accepted by PM, D-34 [Meridian investigation and comparison](docs/engineering/ENG-04-PLAN.md#pm-acceptance-exercise) accepted by PM, D-35 [ENG-06 historical review](docs/reviews/D31-DEMO.md#eng-06-historical-review) accepted by PM, [D-37](DECISIONS.md) local demo and administrator dashboard accepted by PM, ordinary preview remains disabled; security/customer/user validation and deployment pending |
| Hosting | D-38 approves a free authenticated Meridian demo on Render. Production remains out of scope. |
| Northstar | D-39 approves separate Render accounts for historical source summaries and Calgary-only shipment search. |
| Living PRD | v1.4 (conditional design baseline; CR-004 private saved investigation progress approved as Should) |
| MVP | Approved in simulation; architecture A approved for bounded local demo; full MVP, funding, production delivery and targets not approved |
| Data | Existing discovery files only; no fabricated operational evidence |
| Last updated | 2026-12-25 |

## Test the local Meridian demo

On the authorised Mac, run `python3 scripts/d31.py open` from the repository root. Use the dedicated Chrome window and open `.secrets/d31/access.txt` privately in VS Code. Keep passwords and identifiers out of feedback.

1. Choose **Inventory planner**. Use the planner password and search for the exact SKU in the file. Select **Next**, **Investigate observation**, then **Compare observations**. Check the two historical records and the limits on risk, receipt and transfer decisions. Return to page two, sign out and verify Back reveals no results.
2. Choose **Source administrator**. Use the separate password. Check both historical imports and missing-field counts. Refresh and verify that the import times stay fixed. Sign out and check Back again.
3. If anything fails, report the role, step, expected behaviour and observed behaviour. Stop testing immediately if private content appears after sign-out. See the [review checklist](docs/reviews/ENG-14.md) for keyboard checks and measured results.

### Start, recover or close

With Docker Desktop running, use `python3 scripts/d31.py start` once for a fresh demo, then `python3 scripts/d31.py open`. If Docker restarted or the one-day certificate expired, close the demo window and run `python3 scripts/d31.py stop` before starting again. Never bypass a certificate warning.

Use the same stop command after review. It discards the temporary database, audit events and credentials. Restarting imports the pinned originals and issues fresh credentials. There is no persistent user work to restore. For a regression, stop the demo and use a previously reviewed feature revision in a separate clean checkout. See the [local lifecycle](docs/reviews/D31-DEMO.md#local-lifecycle). Public hosting and production recovery remain outside this exercise.

## Start here

| Path | Contents |
|---|---|
| [PRD](docs/prd/PRD.md) | 12 functional requirements, 30 provisional NFRs, stories, rules and acceptance criteria |
| [PRD versions](docs/prd/versions/) | Historical drafts and immutable approved-design snapshots (v1.0, v1.1, v1.2, v1.3, v1.4) |
| [Reviews](docs/reviews/) | PRD / UX simulated VP review and approval gates |
| [MVP scope](project_workspace/01_Product_Strategy/MVP_SCOPE.md) | Approved simulation scope and non-goals |
| [Discovery synthesis](project_workspace/03_Customer_Discovery/DISCOVERY_SYNTHESIS.md) | Northstar, Meridian and internal evidence separated |
| [Customer datasets](project_workspace/04_Customers/) | Existing inputs and analytical registers; no production data |
| [Personas and journeys](project_workspace/08_Product_Design_and_Workflows/PERSONAS_AND_JOURNEYS.md) | User hypotheses and workflow maps |
| [UX design and wireframes](project_workspace/08_Product_Design_and_Workflows/) | Proposed task flows, low-fidelity screens and validation plan |
| [Overall UX design review](project_workspace/08_Product_Design_and_Workflows/UX_DESIGN_REVIEW.md) | Consolidated design-direction approval and remaining validation gates |
| [Technical discovery plan](docs/engineering/TECHNICAL_DISCOVERY_PLAN.md) | Historical discovery plan; see D-27 for bounded local implementation approval |
| [Source feasibility audit](docs/engineering/SOURCE_FEASIBILITY_AUDIT.md) | Eight original inputs, actual record/key checks and integration gap register |
| [Architecture proposal ADR-001](docs/engineering/ARCHITECTURE_PROPOSAL.md) | PM-approved architecture A for local demonstration; security and implementation validation pending |
| [ENG-04 investigation plan](docs/engineering/ENG-04-PLAN.md) | Approved Meridian observation comparison and return-to-search checks |
| [Development backlog BL-001](docs/engineering/DEVELOPMENT_BACKLOG.md) | PM-approved backlog order, dependencies, FR/NFR trace and demo vs MVP acceptance |
| [ENG-12 private investigation plan](docs/engineering/ENG-12.md) | Individual accounts, retention and storage approvals for cross-session saves |
| [ENG-05 evaluation design](docs/engineering/ENG-05.md) | Historical evidence, rule availability and outcome definitions |
| [ENG-07 historical source health](docs/engineering/ENG-07.md) | [Local administrator walkthrough](docs/engineering/ENG-07.md#local-dashboard-walkthrough) and D-36 access limits |
| [ENG-14 local review](docs/reviews/ENG-14.md) | Planner and administrator tasks, keyboard checks and scoring |
| [CI and local delivery](docs/engineering/CI_CD.md) | Development checks and release boundaries |
| [Run locally](docs/engineering/LOCAL_RUN.md) | Docker setup, tests and offline historical import |
| [Local permissions](docs/engineering/LOCAL_PERMISSIONS.md) | Five-role matrix, private test boundaries and pending approvals |
| [Access proposal](docs/engineering/LOCAL_SECURITY_REVIEW.md) | ENG-02 private harness, review and remaining tests |
| [Local implementation handoff](docs/engineering/LOCAL_IMPLEMENTATION_HANDOFF.md) | First executable VS Code Codex task, ENG-00/01; branch, evidence and review gates |
| [Competitive benchmark](docs/competitive-analysis/COMPETITIVE_BENCHMARK.md) | Public product comparison, differentiation hypotheses and proposed roadmap opportunities |
| [KPI framework](project_workspace/07_KPI_and_Analytics/KPI_DEFINITIONS_AND_BASELINE.md) | Definitions, simulation references and proposed targets |
| [Product risk/evaluation trace register](project_workspace/07_KPI_and_Analytics/PRODUCT_RISK_EVALUATION_TRACE_REGISTER.md) | Risk-to-goal linkage, measurement specification and post-launch review plan; no live results |
| [Governance](project_workspace/00_Project_Governance/) | Data provenance, decisions, risks and stakeholders |
| [Next phase](project_workspace/12_Stakeholder_Reporting/NEXT_PHASE.md) | Readiness gates and outstanding tasks |
| [Decision log](DECISIONS.md) / [Changelog](CHANGELOG.md) | Version and decision history |

See [project workspace](project_workspace/README.md) for all 14 numbered folders. Bounded local implementation approved D-27; funding, full MVP validation and hosting/deployment remain separate decisions.

## Commit messages

Use one task per commit. Check `git diff --cached` and describe what changed. For example, `ENG-02: Restrict inventory reads to assigned stores`. Use a registered engineering task or decision ID. Versioned PRD changes use `PRD vX.Y: <summary>` with the matching staged snapshot.

The [commit-msg hook](.githooks/commit-msg) uses Python 3 to check the reference and reject empty or generic summaries. Reviewers verify that the subject accurately describes the diff. Local Git settings do not travel with a clone. In a fresh checkout with no custom hooks, run `git config --local core.hooksPath .githooks` and `./scripts/test-commit-msg.sh` before staging any PRD update. If hooks are already configured, integrate the check with the existing hooks.

## Hosted pages

D-41 approves [guest investigations](https://atlas-meridian.onrender.com/guest). The hosted app serves a fixed HTML selection of ten Calgary exceptions joined by shipment ID to shipments.csv and ten STO-073 cases from the original proactive and reactive shortage files. The examples illustrate comparisons and do not estimate prevalence. All companies and people are fictional.

Open [Atlas](https://atlas-meridian.onrender.com/). Home, About us, Policy, Login and workspace selection keep the base address while signed out. Once Atlas verifies the session, the address shows the account role (`#planner`, `#meridian-admin`, `#coordinator` or `#northstar-admin`) until sign-out or session expiry. Sign out before changing accounts. Investigation starts with an exact SKU search. Links contain no record identifiers.

Under D-42 each guest card opens its own historical investigation. The image build verifies the eight original files and renders only the selected case pages. Northstar joins tickets and activities by exception and shipment, then uses unique ticket IDs for status history. Seven exceptions have tickets, none with a recorded parent. Three auto-closed exceptions have no linked ticket. Meridian shows shortage milestones and the recorded action. Missing actions remain unknown. Run `python3 -m unittest deploy.test_guest_pages` from the repository root.

## D-38 Render demo

Use the free Docker web service with `Render.Dockerfile`, automatic deploys disabled and Render's HTTPS hostname. Configure independent random `PLANNER_PASSWORD` and `ADMIN_PASSWORD` values in Render. Keep the matching local credentials and approved SKU in ignored `.secrets/render/access.txt`. Run `python3 deploy/check.py atlas-meridian.onrender.com` to exercise the accounts over HTTPS.

The container starts a fresh socket-only PostgreSQL cluster and imports the hash-checked originals before serving requests. Sessions and audit events are disposable and lost on restart. Never use this for production. Suspend the service to revoke public access. Redeploy a reviewed revision with new passwords to restore access.

### D-39 Northstar access

Select **Northstar · Source administrator** with the `north_admin` password for six historical file summaries. Select **Northstar · Operations coordinator** with the `coordinator` password and use the exact `shipment_id` from the ignored access file for Calgary AB - DC03. No other location or linked record is authorized. All organizations and people are fictional.

The Render image now imports the eight pinned originals. Configure distinct `NORTH_ADMIN_PASSWORD` and `COORDINATOR_PASSWORD` secrets alongside the two Meridian passwords. Each Northstar reader has a separate PostgreSQL login. Run `python3 deploy/check.py atlas-meridian.onrender.com` to check all four roles and cross-tenant denials.
