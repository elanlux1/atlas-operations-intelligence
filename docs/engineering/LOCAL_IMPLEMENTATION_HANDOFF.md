# ENG-H01: Local engineering execution handoff

Date: 2026-12-23 | PM approval D-27 | PRD v1.4 | Work increment 1: ENG-00 + ENG-01
Status: authorised for local execution, not executed or verified by the cloud conversation.

## Objective

Start a secure, repeatable local development foundation for Atlas Operations Intelligence in the standalone Atlas repository. Candidate A (React/TypeScript, Python/FastAPI, PostgreSQL, Docker Compose) and BL-001 approved for a bounded, historical discovery-data demonstration. Do not claim a full MVP, production readiness or real customer results. No public deployment, external paid services, source writes, new synthetic operational data or unsupported recommendations.

## Instructions to local Codex

Read AGENTS.md, CLAUDE.md, docs/prd/PRD.md, [source feasibility audit](SOURCE_FEASIBILITY_AUDIT.md), [ADR-001](ARCHITECTURE_PROPOSAL.md), [BL-001](DEVELOPMENT_BACKLOG.md) and [evidence policy](../../project_workspace/00_Project_Governance/DATA_PROVENANCE.md). Treat these as authoritative. The PM has granted local VS Code use and approved D-27. Work only in the standalone Atlas repo, not its parent portfolio or any other project. If specialised sub-agents are available, delegate the implementation tasks below with disjoint file ownership and integrate results through the engineering lead. If unavailable, execute sequentially and report the limitation; never claim an agent ran if it did not.

### 1. ENG-00: Environment preflight

- Verify git rev-parse --show-toplevel, git remote -v, git status --short --branch, git rev-parse HEAD. The root must be atlas-operations-intelligence, remote must be https://github.com/elanlux1/atlas-operations-intelligence.git, and working tree must be clean. If not, stop/report; do not overwrite/stash/reset unrelated work.
- On clean main, fetch/synchronise with origin/main via fast-forward only. Create or resume feature/atlas-mvp-foundation after checking its status; do not force-push or merge main. Inspect repo instructions and structure.
- Verify node, npm, Python (Windows py launcher or python), pip, Docker and Docker Compose availability/version; check Docker actually runs. Record exact command output (redact credentials). Select compatible supported versions, lock dependencies, verify license and document install/run steps. Use project-local dependencies and virtualenv/container; request permission if system installation, elevated privileges, paid service or stack change needed. If missing required tooling, report blockers and stop affected tasks; do not silently substitute stack.
- Prepare minimal scaffold: frontend React/TypeScript; backend Python/FastAPI; PostgreSQL service, migration/connection config; Docker Compose with localhost-only bindings if any; .gitignore for .env, secrets, generated build/test artifacts and local DB volumes; .env.example containing variable names only, never actual credentials. Provide local README/run commands. No data-serving API or UI served until access gate; only non-sensitive health status allowed at this stage.
- Establish automated lint/typecheck and test commands; run and record actual results. No fictitious success output.

### 2. ENG-01: Source integrity and import foundation

- Build explicit path allowlist of eight original CSVs in TD-002. Validate available bytes and Git blob/content fingerprints; compute SHA-256 from originals; do not ingest supplemental Group A/B, manufactured master, carrier histories or other nonallowlisted files. Never create or alter any operational records, even to fill gaps or create sample dashboards.
- Implement clearly separated source manifest/raw evidence and scoped canonical read model; actual import time distinct from original event time. Validate field shape, keys, relationship validity, missing and conflicting fields, preserve raw IDs and individual episode grain. Original files read-only, no inferred repair; historical values marked as such.
- Define and test idempotent imports in a disposable local dev database or isolated test transaction. Use existing original rows only. Confirm all eight allowlisted file record counts: shipments 43,565, exceptions 1,865, tickets 1,169, status history 5,957, activity 5,401, reopen events 157, proactive shortage 189, reactive shortage 936. Verify 59,239 total across different grains, not investigations. Verify ticket/exception 1,121 valid, 45 blank, 3 broken; preserve the orphan and two inconsistent activity records from TD-002. No generated operational fixtures (non-operational test configuration/account setup is separate).
- Keep source payloads out of public routes/logs. Do not expose data via web until ENG-02 auth/scope design approved and actual negative tests pass. No AI, email, drafts or live connectors.

### 3. Specialised agent responsibilities

| Agent role | Work and boundary |
|---|---|
| Engineering lead/Platform | ENG-00 preflight, branch, Compose/root scaffold/config, integration and final test report |
| Backend/Data | ENG-01 import allowlist, schema/migrations, lineage, quality validation and idempotence; own backend files |
| Frontend | Minimal application shell and tooling only; no invented metrics or test stock rows, no data UI before ENG-02; own frontend files |
| Security/QA | Review config/loopback/secret exposure, source integrity and test evidence; draft ENG-02 auth/role/tenant/location scope and negative-test proposal; no assertion of security certification |

Coordinate file ownership before edits, use local project instructions, reconcile conflicts without losing work. Hold optional/live features until authorised. Report which agents actually operated and which tasks were blocked.

### 4. Deliver and report

Run actual checks, report pass/fail/blocked with exact commands and shortened outputs, record measured counts and hashes; do not claim a PostgreSQL import or UI startup passed if tooling prevents it. Review git diff and git status, verify original dataset and PRD files unchanged. Commit implementation on feature/atlas-mvp-foundation, push that feature branch to correct Atlas remote only after validation / user-authorised CLI permissions; no force push, no merge into main, no external listener/URL hosting. If push unavailable, provide local commit and blocker. Preserve unrelated work. Provide:
- verified root/remote/branch/HEAD; versions and blockers;
- code paths changed and actual agent responsibilities;
- data admission/counts/relationship/hash and import test results;
- test commands and results, known limitations, branch/commit and PR link if created; no deployment claim;
- local run command and localhost URL only if actually started and verified (health-only before access gate);
- ENG-02 proposed local access model, security review and next acceptance tasks. Do not proceed to exposed data UI absent access gate.

## First task for the PM

Open Codex in standalone Atlas VS Code after syncing a clean main. Ask Codex to read this file and execute ENG-00 and ENG-01 now, using specialised agents where available, and report actual results. No separate approval for these local project tasks is needed under D-27. If Codex cannot launch local sub-agents, it should complete feasible work directly. When the report is returned, review the feature-branch changes and security gate before proceeding to Search/Investigations.

No private local path is stored in this public project repository. Direct cloud-to-Windows IDE control is not established; local execution requires the local Codex session.
