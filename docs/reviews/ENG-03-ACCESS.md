# Search access review · 2026-12-23

**Hold data access.** The PM approved the assessment, permission matrix and simulated review. The disabled local preview may continue. All stakeholders are fictional. These desk reviews record outstanding requests only. No external requests were sent and no accounts were granted.

## Phase 1 — Evidence and gaps

Reviewed revision `e16469d` against [FR-002 and FR-012](../prd/PRD.md), [ENG-02–04](../engineering/DEVELOPMENT_BACKLOG.md) and [GAP-07](../engineering/SOURCE_FEASIBILITY_AUDIT.md). The [prior checks](../engineering/SEARCH_READINESS.md) passed 13 isolated backend tests on a clean image and two frontend tests. The backend tree is unchanged since `6ea7ce9`. This review did not rerun those tests.

- [The HTTP test](../../backend/test_private.py) uses a temporary database role. [The login test](../../backend/test_login_role.py) checks database isolation separately. Neither proves each browser session reaches the correct database principal. [The running API definition](../../backend/main.py) exposes health only.
- Private tests reject mismatched identifiers, mixed stores and absent grants. The [security review](../engineering/LOCAL_SECURITY_REVIEW.md) found no overlapping IDs across tenants. Request authorised examples for that test. Never manufacture collisions or missing links.
- A planner should be able to identify a historical observation without mistaking it for current availability. A coordinator should reach only permitted linked evidence. Both user journeys remain unvalidated.

## Phase 2 — Proposed permissions

Every application grant remains denied. Each row describes a separate decision. No implied tenant-wide access.

| Tenant and role | Requested read | Boundary and missing evidence |
|---|---|---|
| Meridian inventory planner | Exact SKU within one explicitly assigned store | Private tests only. Request the store assignment and field approval below. |
| Meridian inventory planner | Exact source ID detail | Separate action. Recheck the same store and reject ambiguous matches. |
| Meridian inventory planner | Store-only or SKU across assigned locations | Defer until permitted locations, query scope and pagination are validated. No warehouse coverage established. |
| Northstar operations coordinator | Exact shipment, ticket or exception and permitted links | Defer until the owner maps records and links to locations and approves fields for each type. |
| Both tenants, all remaining role/action combinations | None | Deny, including raw files, exports, writes and administration. |

For the first two rows, review the [private projection](../engineering/LOCAL_PERMISSIONS.md) field by field. Proposed display fields are SKU, store, historical system stock units, snapshot time, source kind and source ID. Keep tenant, ordinal, checksum and import time internal pending review. The private harness currently returns the latter three to tests. Verify the final response allowlist before release. Missing quantities and times remain unknown.

## Phase 3 — Simulated review decisions

| Reviewer | Outcome | Evidence requested for reconsideration |
|---|---|---|
| PM and customer data owners | Hold on grants | Confirm permitted use, each role, action, field and exact location. Provide Northstar mapping separately. |
| Customer IT | Hold | Document identity claims, provisioning, expiry and revocation. Demonstrate independent application and database grants bound to the same principal, including logout, reassignment and browser return. |
| Security | Hold | Approve session controls, encryption, key ownership, privacy, residency, retention and deletion. Demonstrate protected persistent audit storage, a dedicated writer and fail-closed behaviour. |

Record each decision in a restricted system with owner, date, scope, individual account, effective period, version and revocation owner. Keep credentials and personal information out of Git. Reference only non-sensitive decision IDs here.

**Next review.** Start with Meridian exact SKU in one assigned store. Require scoped owner decisions and documented negative tests for denial, revocation between pages, stale browser state and audit failure. Record revision, commands, results and unresolved gaps for PM and Security. Keep unverified paths closed. A limited pass cannot complete ENG-03 or authorise ENG-04.
