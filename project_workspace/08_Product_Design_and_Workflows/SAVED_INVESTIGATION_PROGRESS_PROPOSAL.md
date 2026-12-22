# UX-010: Saved investigation progress (Option B approved)

Date: 2026-12-22. Emily Rodriguez (simulated UX lead). Awunti Elan approved Option B as CR-004 on 2026-12-22. PRD v1.4 Should sub-feature within FR-003; core workspace remains Must. Conditional design/discovery only; no customer test, real records or implementation.

## Problem and user story

Northstar discovery scenario describes substantial waiting for carrier/warehouse responses (stakeholder estimate, not measured production behaviour); interrupted work can require repeated source lookup. The product hypothesis is that resuming a workspace could reduce repeated active work while waiting for evidence. No savings claimed.

As an Operations Coordinator or Inventory Planner, I want to save the context of an interrupted investigation and reopen it later, so I can resume verification without searching again or mistaking older observations for current facts.

## Options

| Option | Proposed behaviour | Trade-off |
|---|---|---|
| A: Recent/bookmarked investigations | Save a permitted record or alert reference and selected context; resume by reopening it with fresh evidence and current authorisation. | Smaller effort and privacy footprint, but limited information about unfinished checks. |
| B: Private saved investigation draft (PM-approved, Should) | Explicit Save progress in workspace; save linked authorised IDs, selected section, evidence references, checklist of unresolved checks, and optional user-entered notes only if customer policy permits. Show permitted private drafts in My investigations. Explicit Resume refreshes evidence and distinguishes prior draft metadata from current facts. | More useful for interrupted work, requires Atlas-owned state, retention, access and concurrency design. Customer/technical/security validation required; no partner assignment, official status changes or shared handoff. |

## Proposed behaviour and fields

- Save explicitly to Atlas-owned private workspace state, not the TMS/WMS/carrier/ticket/inventory system. Associate with owner, tenant, permitted linked record/episode/alert, saved timestamp, selected view and unresolved check state. Use minimal permitted references rather than storing copied source record contents or credentials.
- Optional notes are user-entered, labelled as unverified analyst notes and not operational facts or automatically used as AI evidence; only if customer retention, security, privacy and allowed-content rules permit. No generated notes/history, no fabricated cases. Notes do not replace evidence.
- My investigations shows only currently authorised drafts, last saved time, linked context and optional draft check status (not official ticket status). Save status distinguishes successful, failure and unsaved changes; allow authorised user to delete own draft under customer retention rules.
- On resume re-authorise all references, refresh admissible evidence and recalculate applicable shortage/transfer recommendations under current approved rules. Show source changes, stale/unavailable evidence and unresolved checks; never reuse an old recommendation as valid. If permissions revoked or reference inaccessible, hide protected existence and content, including notes that may disclose it; no backdoor via caches.
- Reconcile concurrent edits/version checks and interrupted save; no silent overwrites. Drafts are not ticket creation, case ownership/assignment, closure, alert acknowledgement, organisation-wide workflow, or stock reservation or execution. No collaboration, handoff, automatic communication or shared note scope committed.

## Proposed acceptance criteria (not executed)

1. Given an authorised existing workspace and approved draft retention policy, user can explicitly save its minimal context, receives a truthful save state and sees it in permitted private drafts. No upstream change.
2. Given valid draft on resume, re-authorise and retrieve current evidence; show draft metadata and any changes/gaps separately; invalidate stale or affected recommendation under FR-010.
3. Given revoked permissions, deleted/expired draft or inaccessible record, no protected record, existence, note or source reference disclosed. Other tenants/users cannot read or modify private drafts.
4. Given save failure or concurrent version conflict, user receives clear feedback; no false success or silent overwrite. Delete/retention actions follow customer policy and audit requirements.
5. Given permission to add a user note, mark its provenance as user-supplied/unverified, don't treat it as a verified operational fact or source-system event.

## Validation and scope

FR-003 extension approved as Should sub-feature, supporting FR-004–007, FR-010, FR-012; NFR-007/008, 012/013, 015, 017/018, 023, 024, 030. CR-004 explicitly approved by PM and reflected in PRD v1.4; no new FR ID. Engineering to estimate storage, identity, draft model, freshness, concurrency, recovery, security and retention. UX test interrupted-task resumption and repeat active lookup minutes using existing admissible records/customer-supplied tasks; no fabricated inputs or test results. Customer approval of permitted note content, retention/deletion/access and draft privacy needed. Option A is a lower-risk alternative if B's dependencies cannot be met. No implementation/IDE access approval.
