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

For the first two rows, review the [private projection](../engineering/LOCAL_PERMISSIONS.md) field by field. Proposed display fields are SKU, store, historical system stock units, snapshot time, source kind and source ID. Keep tenant, ordinal, checksum and import time internal pending review. Only the separately gated private detail response retains the latter three fields. Verify the final response allowlist before release. Missing quantities and times remain unknown.

## Phase 3 — Simulated review decisions

| Reviewer | Outcome | Evidence requested for reconsideration |
|---|---|---|
| PM and customer data owners | Hold on grants | Confirm permitted use, each role, action, field and exact location. Provide Northstar mapping separately. |
| Customer IT | Hold | Document identity claims, provisioning, expiry and revocation. Demonstrate independent application and database grants bound to the same principal, including logout, reassignment and browser return. |
| Security | Hold | Approve session controls, encryption, key ownership, privacy, residency, retention and deletion. Demonstrate protected persistent audit storage, a dedicated writer and fail-closed behaviour. |

Record each decision in a restricted system with owner, date, scope, individual account, effective period, version and revocation owner. Keep credentials and personal information out of Git. Reference only non-sensitive decision IDs here.

**Next review.** Start with Meridian exact SKU in one assigned store. Require scoped owner decisions and documented negative tests for denial, revocation between pages, stale browser state and audit failure. Record revision, commands, results and unresolved gaps for PM and Security. Keep unverified paths closed. A limited pass cannot complete ENG-03 or authorise ENG-04.

## Follow-up security review · 2026-12-23

**Hold remains.** PM authorised three isolated engineering tasks. The results below supersede the earlier test coverage assessment only. No user or location grants changed.

| Check | Evidence at revision `1ae64f7` | Remaining limit |
|---|---|---|
| HTTPS identity | A private HTTPS client retrieved an existing Meridian observation only with a matching non-owner PostgreSQL login. An unbound account with the same application scope was denied. Revoking the database grant blocked the next request on the same connection. | One disposable login and test callback. Customer identity provisioning, multiple user connections and browser navigation remain unverified. |
| Audit writer | A dedicated temporary login inserted redacted events independently of rollback. Reads, changes, deletion, truncation and switching to the administrator were denied. Losing insert permission invalidated the active session even after permission was restored. | Disposable storage. Encryption, key ownership, retention and deletion still require review. |
| Session enforcement | Idle expiry and revocation immediately before the final audit decision returned empty denials. The private handler now honours the audit decision before returning rows. | Browser history, linked records, overlapping identifiers and revocation between pages remain unverified. |

The security agent implemented the writer checks. The lead integrated and tested the changes. Ruff and strict mypy passed on the final backend build. All 14 tests passed in 109.548 seconds. Docker removed the disposable database and network.

```sh
docker build -t atlas-eng03-hardening .
ATLAS_TEST_IMAGE=atlas-eng03-hardening ./scripts/security-check.sh
```

Next, request the Meridian owner’s scoped decision and IT and Security decisions listed above. Keep the public application limited to the disabled local preview and health endpoint.

## Browser checkpoint and decision requests · 2026-12-23

Ran `python3 scripts/check-preview-browser.py` against the local preview on port 5173 with a temporary macOS Chrome profile. On initial load and return from a blank page, controls were disabled, cookies visible to JavaScript were absent and local and session storage were empty. HTTP probes confirmed no-store and empty 404 responses for GET /search, /detail, /login and /admin. Chrome logged certificate parsing and display diagnostics. This HTTP check establishes no browser TLS or authenticated session coverage.

**Pending decisions under GAP-07.** No approval inferred and no request transmitted. Record approve, decline or revise with reviewer, scope, effective dates and restricted reference. Until then keep Search disabled.

| Decision owner | Specific request | Default while pending |
|---|---|---|
| Meridian data owner and PM | Approve or revise one planner’s exact SKU query in one assigned store for the six proposed display fields above. Identify the authorised account, store and revocation owner through the restricted process. | No access, including detail or other stores |
| IT | Specify identity provider, account-to-database mapping, reassignment and revocation procedure. Confirm trusted TLS configuration and key ownership. | Disposable test identities only |
| Security and privacy owners | Specify approved storage location, encryption at rest, key rotation, audit readers, retention period, backup expiry, deletion verification and incident owner. Confirm whether source references may appear in responses or logs. | No persistent audit store or new operational copies |

Before releasing any records, verify an authorised browser session clears prior results on logout, timeout, reassignment and revocation, including Back, refresh and page changes. Require server-side revalidation and confirm restricted fields never reach the browser. The static check cannot exercise those cases.

## Simulated decision review · 2026-12-23 · revision 2435c76

**Keep Search disabled.** This desk review used the 14 passing private tests and closed preview checks above. No new tests, external approvals or customer evidence were obtained.

| Perspective | Disposition | What changed and what would reopen the decision |
|---|---|---|
| Meridian | Hold access | The exact SKU test supports the proposed single-store workflow. Only the owner and PM can confirm the individual assignment, permitted fields and revocation owner. No such decision is recorded. |
| IT | Accept isolated identity test, hold provisioning | A mismatched login and a revoked database grant were denied. Require an approved identity mapping and trusted browser session tests covering reassignment and history return before provisioning. |
| Security and privacy | Accept isolated writer test, request response revision | Insert-only permissions and audit failure handling passed. At revision 2435c76, private Search returned nine fields against six proposed for display. Storage, encryption and retention decisions remain open. |

**First engineering action.** In the private harness, keep ordinal, checksum and import time available for internal validation. Explicitly allow only the six proposed display fields in Search responses and test the exact keys over HTTPS. Keep detail separately gated. This can be tested without granting access or deciding customer policy. Reassess the field list when the owner responds.

## Private Search field verification · 2026-12-23

The field revision above passed in the isolated harness. Every returned HTTPS Search row had exactly the six proposed keys. A separate projection check compared the six values with an existing Meridian observation. Private detail retained nine fields. No permissions changed.

Ran `docker build -t atlas-eng03-fields .` and `ATLAS_TEST_IMAGE=atlas-eng03-fields ./scripts/security-check.sh`. Ruff, strict mypy and all 14 tests passed. The runner removed the temporary database and network. Owner review, policy decisions and authenticated browser tests remain open.

## Authenticated browser follow-up · 2026-12-23

Ran the following locally on macOS with Docker and Chrome. The preview check requires the closed shell on loopback port 5173. The session test uses its own temporary loopback port, disposable profile, test credentials, empty store scope and no database or operational mounts.

```sh
docker build -t atlas-auth-browser .
python3 scripts/check-preview-browser.py
python3 scripts/check-auth-browser.py
```

The preview passed again. Chrome authenticated over HTTPS, confirmed an active session and received a denial for an unscoped Search request. Logout without a CSRF token failed. After valid logout, simulated idle expiry, grant version change and revocation, an explicit session check returned 404 on both Back and a fresh visit. Web storage was empty and JavaScript could not see the session cookie.

Chrome logged display and certificate parsing diagnostics. The temporary profile accepted only the test key as a certificate exception. This does not establish trusted customer TLS. The test driver explicitly rechecks the session on empty pages. Automatic revalidation and clearing previously displayed records in a connected UI remain unverified. Customer permissions, privacy and storage decisions remain pending. Search stays closed.

## Automatic session checks in the private browser harness · 2026-12-23

Ran `python3 scripts/check-auth-browser.py` against the data-free test container. The page cleared its session indicator and CSRF value on departure and automatically queried the server on return. A valid session restored the indicator after Back. After logout, simulated idle expiry, grant version change or revocation, Chrome showed denial and an empty panel on Back and fresh navigation. The driver checked page state before its independent HTTP assertion.

These checks cover the disposable test page only. The certificate exception and Chrome diagnostics above still apply. Clearing inventory results and revalidating a connected Search screen remain untested. No store grants or customer records were used.

## D-30 simulated stakeholder meeting

2026-12-23 · Evidence through `e9c1895` · Fictional portfolio simulation

The PM authorised this meeting. The following perspectives are simulated assessments of the evidence above. No independent stakeholder signatures or approval references were supplied.

**Decision requested.** May one Meridian inventory planner search an exact SKU in one assigned store using the six historical fields? Detail, other locations, current availability and transfers are outside this request.

| Perspective | Finding | Decision or outstanding request |
|---|---|---|
| Engineering | All 14 private regression tests passed, including the six-field HTTPS check. Chrome verified automatic revalidation for a valid session and four invalidation scenarios on a data-free page. | Close the private field revision. Still verify removal of displayed results in the connected UI before release. |
| Meridian | The proposed lookup preserves historical stock context. No approved assignment was presented. | Hold. Request the owner’s restricted grant reference covering the account, store, six fields, effective period and revocation owner. |
| IT | The isolated login binding and browser lifecycle evidence supports further testing. The browser used a temporary certificate exception. | Hold. Request the identity mapping, provisioning and reassignment procedure, trusted TLS configuration and key owner. |
| Security and privacy | The writer and response minimisation checks passed. Temporary storage cannot demonstrate persistent protection or deletion. | Hold. Request the approved encryption, residency, audit readership, retention, backup expiry and deletion decisions. |

**Outcome.** Retain the disabled preview. Reopen each decision only against its corresponding evidence. Share non-sensitive reference IDs or approved redacted excerpts for review. Keep account assignments, credentials and personal information outside Git.

## D-31 local simulation approval

On 2026-12-23 the PM explicitly approved the lookup requested in D-30 for this fictional portfolio simulation. This resolves the PM decision for the local exercise. D-31 is the simulation reference. No separate customer, IT or Security signatures are claimed.

**Approved scope.** One simulated Meridian inventory planner may perform an exact SKU search within one assigned store. Return only SKU ID, store ID, historical system stock units, inventory snapshot time, source type and source record ID. Use the original allowlisted Meridian observations and preserve unknown values. Exclude detail, other stores, exports, writes, current availability and transfers.

**Implementation boundary.** Start with the existing isolated single-store test setup. A store selected from the original observations for a disposable test is a test input only. It establishes no customer entitlement. Do not infer a standing account or store assignment. Keep the ordinary preview closed during integration testing. Verify the scoped response and clearing of displayed results after access loss before enabling any interactive use.

D-30 remains the record of unresolved external identity, trusted TLS, storage and retention requirements. This decision grants no live connection, hosting, production access or deployment permission.
