# ENG-02 local access proposal

2026-12-23 · [D-27 handoff](LOCAL_IMPLEMENTATION_HANDOFF.md) · [FR-012 and NFR-011–019](../prd/PRD.md) · [BL-001](DEVELOPMENT_BACKLOG.md)

**Gate closed.** Only a local shell and non-sensitive health status may be served. The design below needs PM and security review, approved permissions and passing negative tests before any data access through the application. All companies and people are fictional. No certification, customer access or hosting approval is implied.

## Foundation review

Static inspection on 2026-12-23 covered Compose, the API, import code, SQL and source pins. Runtime checks are separate.

- Host ports bind to IPv4 loopback. PostgreSQL has no published port. Only the offline importer shares its internal network. FastAPI serves `GET /health` with documentation disabled. The API has no database credentials or CSV mounts.
- An independent read-only check matched the eight individual mounts to TD-002 and the manifest. Git blob IDs, SHA-256 values, field widths and row counts matched across 59,239 records of different grains. The importer validates bytes before parsing, uses one transaction and prints only aggregate success or an error class.
- The ignored local `.env` supplies the database password. Docker operators can inspect environment values. Avoid sharing expanded Compose configuration or container inspection output. The importer runs schema setup as the database administrator. Append-only triggers deter accidental changes but an administrator can override them. Treat host and Docker access as privileged.
- The historical views include tenant keys and raw references. They do not enforce user permissions. Keep them inaccessible to web services until separate roles, restricted projections and the tests below are in place.

## Proposed local controls

1. Provision individual operator accounts offline, with no default credentials or invented customer identities. Use local password verification with a maintained Argon2id library, rate limiting and opaque server-side sessions. Require local HTTPS, an HttpOnly Secure SameSite=Strict cookie, session rotation at sign-in, idle and absolute expiry, and invalidation on logout or revocation. Check origin and CSRF protection for state changes. Deny when identity or policy is unavailable.
2. Load an approved account grant on every request. Bind one tenant, allowed actions, field permissions, locations and grant version on the server. Request parameters may narrow scope only. Derive a record’s namespace from its pinned source. A missing grant, unverified location mapping or ambiguous link cannot widen access.
3. Keep import and migration rights separate from the API. Give the API a non-owner, read-only PostgreSQL role without row security bypass. Restrict it to approved projections. Apply row security with transaction-local scope, deny absent scope, and verify isolation on pooled connection reuse. Scope both sides of each join by tenant, record type, ID and permissions before returning fields, counts, links or pagination.
4. Disable shared caches and send `Cache-Control: no-store`. Clear prior views on logout, scope change or failed revalidation. Avoid persisting evidence in browser storage. Record UTC time, pseudonymous actor, tenant, action, policy version, outcome and correlation ID in a restricted audit sink. Exclude credentials, query strings, record IDs, raw notes, source payloads and database errors from logs. Audit grant changes and denials. Agree retention and deletion before use.

| Proposed role | Maximum read access with explicit grants |
|---|---|
| Operations Coordinator | Scoped shipment, ticket, episode and validated activity links |
| Customer Service Agent | Approved status fields only, excluding internal comments and staff identifiers |
| Inventory Planner | Historical SKU and stock observations for permitted stores |
| Operations Manager | Scoped triage and permitted evidence within assigned locations |
| System Administrator | Redacted source health and audit metadata only, without implicit operational access |

Meridian supplies `store_id`. Apply each store grant independently, including comparison results. Northstar shipment origin and destination labels lack an approved entitlement mapping. Deny location-limited reads until a mapping exists. A tenant-wide grant requires explicit approval. Suppress unverified joins and unauthorised references even where an authorised parent contains a raw foreign key.

## Acceptance checks still required

Use isolated non-operational account configuration and existing [TD-002 originals](SOURCE_FEASIBILITY_AUDIT.md) only. Run these checks against private test handlers and the database before enabling application access. Repeat for every new route.

| Check | Expected result |
|---|---|
| Missing, invalid, expired, logged-out or revoked session, including previously loaded pages | No evidence returned on the next request, no cached content after revalidation |
| Allowed read followed by a different account on the same connection | Exact permitted fields and provenance for the first account, independent scope for the second |
| Cross-tenant search and direct detail in both directions, forged scope parameters, disallowed store for a shared SKU, wrong role, unauthorised admin access | No data or existence signal. Compare status, body, headers, totals and pagination against a no-match request |
| Linked evidence, comparison, quality flags, orphan and conflicting activity links | No inaccessible identifiers, inferred joins, hidden counts or protected notes |
| Missing database scope, raw table access, writes and configuration changes by the reader | Denied. Review grants and verify no mutation |
| Logs, traces, failure responses, session changes and audit access | Redacted decisions appear only to entitled reviewers. No credentials or source content |
| Disabled capabilities and source files | No public import, CSV, export, AI, draft, notification or connector access |

**Evidence gap.** A read-only check on 2026-12-23 collected all nonempty values in columns ending in `_id` from the six Northstar and two Meridian CSVs, then intersected the two sets using exact string equality. There were zero shared values. Use existing IDs to test cross-tenant denials in the private harness. The overlapping-ID scenario remains unverified pending authorised examples from the data owners. Do not copy or manufacture rows.

Before opening the gate, record the reviewed grant matrix, test commands, commit, measured outcomes and unresolved exceptions. Request identity, location, privacy, encryption, key management and retention decisions from the PM and security owners under TD-002 GAP-07. Keep future features disabled until their own reviews pass.

## ENG-02 private implementation

The PM authorised local work on the proposed controls. No customer grants or permission to serve records were supplied. The application still exposes only the shell and health check. The following modules are for isolated acceptance testing.

- `backend/auth.py` starts with zero accounts. Tests provision temporary operators with random credentials and Argon2id hashes. Five failed attempts in a minute throttle the entire local harness. Sessions rotate at sign-in, expire after 15 minutes idle or eight hours total, and end on logout, revocation or a grant change. A process-local buffer holds at most 4,096 pseudonymous events. Restarting clears all state.
- `backend/private_access.py` constructs a separate in-process FastAPI test application. TestClient simulates HTTPS and checks cookie attributes, origin, CSRF, store and field boundaries. There is no TLS listener. Only a Meridian planner with an explicit store can reach the test lookup. Northstar, unrecognised roles, links and administration remain denied.
- `backend/002_access.sql` is a one-time transaction exercise. A non-login view owner reads through row security. The invoking database role must have a matching enabled Meridian store grant and planner membership. The view omits notes and unrelated fields. Tests use an administrative connection with SET LOCAL ROLE and roll back all changes. Never give such a connection to an application. Verify dedicated non-owner login connections and role lifecycle before integration.
- `backend/test_private.py` binds a temporary operator to a single test role. Only the test supplies a lookup. It requests existing observations and checks denials against the same empty response. No real user grants are installed.

Run the backend checks from [the local guide](LOCAL_RUN.md). If Docker cannot export a new image but already has the exact locked dependencies, mount the backend read-only for verification.

```sh
docker compose run --rm -v "$PWD/backend:/app:ro" importer sh -c 'ruff check . && mypy --strict . && python -m unittest -v'
```

Remaining gates include reviewed identities and entitlements, local TLS and browser revalidation, durable protected audit storage and retention, true non-owner connection isolation, linked-record and overlapping-ID coverage, and review of each future route.

### Verification on 2026-12-23

The dependency image passed pip check. Docker hit an I/O error exporting a subsequent image while host disk space was low. The read-only mount above used the installed dependencies and current source. PostgreSQL initially rejected a regrole constant in the grant constraint. After switching to to_regrole, Ruff passed, strict mypy reported no issues in eight files and unittest reported eight tests passed in 7.637 seconds. After disk space recovered, docker compose build importer succeeded. Running the same checks without the mount passed Ruff, strict mypy and all eight tests in 14.780 seconds. The remaining gates above are open. No operational routes were activated.

## ENG-02 isolated transport, login and audit checks

On 2026-12-23, `./scripts/security-check.sh` passed Ruff, strict mypy on 11 files and 12 tests in 68.578 seconds. The lead integrated TLS and the isolated runner. Backend/Data added the independent login test. The authentication agent implemented the PostgreSQL audit option and its tests.

- HTTPS ran on an ephemeral container loopback port with TLS 1.2 minimum. A client rejected the untrusted certificate and plaintext failed. Explicit certificate trust enabled cookie login and CSRF-checked logout. The test used an empty lookup. Browser navigation and a deployed identity provider remain untested.
- A separate PostgreSQL login read only the granted Meridian store. Raw data, edits, grant inspection and privileged role switches were denied. Revocation took effect on the existing connection. The data owner still needs to approve actual users, stores and field permissions.
- An optional PostgreSQL sink committed pseudonymous events independently of a rolled-back transaction. The writer role could insert only. The test used an administrative connection with SET LOCAL ROLE for audit writes. A dedicated writer login, encrypted persistent storage, retention and deletion policy still require review. A failed write clears local accounts and sessions and requires offline provisioning again.
- The script removed the disposable cluster and its audit events. No identity, grant, certificate, listener or audit storage was installed in the running demo. The health API remains isolated. The original gaps around Northstar location mapping, overlapping IDs, linked evidence and browser revalidation remain open.
