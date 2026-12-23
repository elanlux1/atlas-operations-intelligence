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
