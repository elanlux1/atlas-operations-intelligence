# ENG-12 · My investigations

2026-12-25 · Fictional simulation · [PRD v1.4, FR-003 and CR-004](../prd/PRD.md) · [Backlog](DEVELOPMENT_BACKLOG.md)

**PM approved on 2026-12-25.** [D-40](../../DECISIONS.md) authorises local engineering work on private saves across sign-ins. Keep saves and optional notes disabled until the applicable controls below are verified. [ENG-12 backlog](DEVELOPMENT_BACKLOG.md) covers an optional feature. The existing read-only workspace must continue working independently.

## Proposed experience

1. A planner selects an authorised observation or comparison and chooses **Save progress**. Show the store, SKU and unresolved personal checks before saving. Keep the workspace visibly unsaved until the server confirms the version and save time.
2. On a later sign-in, **My investigations** lists only accessible drafts, newest save first. Let the owner filter by SKU, location and view. Resolve labels from authorised records. An empty list should explain how to save a first draft without suggesting hidden records exist.
3. **Resume** rechecks permissions and retrieves the latest permitted evidence. Distinguish the saved time from the observation time. Show changed or unavailable evidence explicitly when verifiable, otherwise mark change status unknown. Never reuse cached conclusions.
4. **Delete** asks the owner to confirm and reports success only after confirmation. A draft represents personal progress. No case closure, assignment or sharing is included.

## What can be recovered

The Meridian workspace retrieves historical stock observations on demand. An observation is not a record of a planner's investigation. Existing audit events cannot reconstruct a selected SKU, comparison or personal progress. Start with an empty list. Never backfill from searches, audit events or stock rows.

## Approval register

Awunti Elan granted PM approval for the plan under D-40. Record the remaining customer decisions, technical evidence and security reviews with dates and owners before enabling the feature. The proposed reviewers describe responsibilities and do not imply staffing commitments.

| Decision | Proposed reviewers | Evidence needed to proceed |
|---|---|---|
| Individual accounts | Customer identity owner and security | Approved sign-in provider or provisioning procedure, immutable person and tenant identifiers, store grants, role changes, revocation and account deletion rules |
| Retention and deletion | Customer data owner and privacy reviewer | Retention interval, event starting that interval, expiry enforcement, deletion deadline, backup expiry, audit retention and treatment of revoked owners |
| Storage and recovery | Engineering, security and PM | Approved durable store, data location, encryption and key ownership, least-privilege access, restore test, cost approval and rollback procedure |
| Optional notes | Customer data owner and privacy reviewer | Explicit permission, allowed content and limits, redaction and deletion policy. Leave disabled without approval |
| Release | PM and security | Review of the scoped design, negative tests and recovery evidence before enabling access. Hosting changes require separate approval |

## Local implementation scope

- **Identity.** The demo provisions one login per role. Introduce stable individual identities within each tenant before storing cross-session drafts. A role, device or store cannot establish individual ownership.
- **Retention and notes.** Obtain customer decisions on retention, deletion, backup expiry and whether notes are allowed. Leave notes off by default. Label any permitted notes as unverified and exclude them from operational evidence.
- **Storage.** The demo database resets on restart. Review encrypted Atlas-owned storage, key access, restore and deletion before promising persistence. Keep only the approved references, owner, tenant, view, personal check state, save time and version. Never copy stock payloads, recommendations or credentials.
- **Access.** Check owner, tenant, role and current store grant on every list, save, resume and delete. Resolve evidence again on resume. Do not disclose inaccessible drafts through counts or errors. Keep sensitive content out of logs, URLs and persistent browser storage.

Keep the draft store separate from the disposable demo database and read-only source connections. Use an opaque draft ID, derive ownership from the authenticated account and require the expected version on updates and deletion. Prevent duplicate writes after retries. On a version conflict, preserve unsaved edits and offer to reload the latest version. Enforce expiry on reads even if cleanup is delayed. Ensure restore procedures cannot revive expired or deleted drafts.

## Acceptance checks before enabling private drafts

1. Save from an authorised observation in the original files. Sign in again as the same individual and resume using fresh evidence. Distinguish the saved time from the historical snapshot time.
2. Verify another individual with the same role and store cannot discover or modify the draft. Repeat with another tenant, a revoked grant and an expired session.
3. Reject stale versions without overwriting progress. Exercise interrupted saves, expired and deleted drafts, and missing evidence. Show no success message for unconfirmed writes.
4. Verify retention, recovery and redacted audit behaviour. Keep ordinary investigation and comparison available when saving is disabled.
5. Restart the application and verify a permitted draft survives. Test the agreed expiry boundary, delayed cleanup and backup restore. Verify a replacement account with the same role or display name cannot inherit the original owner's drafts.
