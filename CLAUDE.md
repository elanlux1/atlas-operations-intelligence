# Instructions for Claude in this repo

This repo documents Awunti's AI PM portfolio project, Atlas Operations Intelligence. When Awunti provides new information or a new document version:

1. **PRD updates:** replace `docs/prd/PRD.md` with the new version, and save a frozen copy as `docs/prd/versions/PRD-vX.Y.md`. Never edit an old frozen copy.
2. **Changelog:** add a `CHANGELOG.md` entry with Added / Changed / Removed sections.
3. **Commit:** one commit per version, message `PRD vX.Y: <summary>`, then push to `main`. (Tag pushes are blocked from Claude sessions, so don't use tags.)
4. **Decisions:** add or update rows in `DECISIONS.md` when a decision is made or reopened.
5. **New artefact types** (interview notes, personas, roadmap, evals, etc.): put them under `docs/<type>/` and link them in the README structure table.
6. **README:** keep the "Current status" table in step (version, phase, date).
7. Keep writing clear, concise and short. Keep the note that all companies and people are fictional.

## Mandatory evidence restriction (approved 2026-12-18)

Only use existing discovery data or data obtained from the customer. Never create operational cases, source histories, transaction records, timestamps or a missing denominator to support a finding. Do not treat previously generated supplemental datasets as corroboration, even if they look realistic. Preserve originals, record missing values as unknown, request customer evidence and stop any unsupported conclusion. Original discovery files are fictional simulation inputs; no production claims. Read project_workspace/00_Project_Governance/DATA_PROVENANCE.md before data work. Do not mark the PRD, technical architecture, KPI targets, funding or delivery approved without the relevant explicit decision.
