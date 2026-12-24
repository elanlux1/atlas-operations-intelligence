# ENG-07 · Historical source health

2026-12-24 · Local fictional simulation · FR-001/004/005/007/012

## Private verification

The [offline check](../../backend/source_health.py) reads the two Meridian stock sources after admission. Each summary contains the source kind, database import time, record count and separate counts of blank or missing system stock and snapshot times. A recorded zero is present. Both fields may be missing on the same row, so adding the counts does not yield a case total.

The check compares each admitted digest and row count with the pinned manifest. Empty or partial imports and metadata mismatches yield no summary. A database error must never become zero gaps. The importer remains responsible for byte verification. The database timestamp describes ingestion only. Live availability, stock freshness and source authority remain unknown.

Run `sh scripts/security-check.sh` with the current local test image. [Import tests](../../backend/test_history.py) exercise empty, partial, complete and repeated admission. [Access tests](../../backend/test_access.py) verify the assigned planner cannot execute the query. These tests use disposable transactions and original files.

## Screen 6 access decision

D-36 approves a separate dashboard in the isolated demonstration only. The [private test matrix](LOCAL_PERMISSIONS.md) and planner permissions remain unchanged. The ordinary health endpoint remains non-sensitive.

Approved local scope is one separate Meridian administrator with read-only access to the two summaries above. Show historical import status, unavailable live monitoring and missing policy separately. Redact failures to a generic unavailable state. Exclude source paths, raw rows, hashes, exception text, credentials, audit records and Northstar. Audit visibility requires its own field and retention decision.

Before serving a view, review isolation, least-privilege database access, audit failure handling and session expiry. Verify planner and cross-tenant denials, identical responses for absent and forbidden resources, revocation, sign-out and Back. Keep the offline query out of the web process.

## Local dashboard walkthrough

1. Open the dedicated Chrome window with `python3 scripts/d31.py open` after local [startup](../reviews/D31-DEMO.md#local-lifecycle). Choose **Source administrator**. Use the administrator password from the local access file. The planner password belongs to a separate account.
2. Check both stock sources. Compare row counts, missing stock values and missing snapshot times. Import times are UTC. A count of zero means the corresponding field was populated throughout that file. It says nothing about accuracy or freshness.
3. Refresh the summary. The timestamps should stay fixed because refreshing reads the same historical import. Confirm the policy and monitoring limitations are clear.
4. Sign out and use Back. No summary should remain. Sign in as **Inventory planner** with the separate planner password to return to Search.

### Access implementation

The offline importer stores only five columns for each allowed source in a dedicated [summary table](../../backend/004_health.sql). The application uses a separate read-only database login. The administrator has no store grants. The summary endpoint accepts an empty JSON object and never takes a tenant, source or filter from the client. A session poll checks column access without fetching rows or extending the idle timeout. Successful summary reads require a committed audit decision. Driver details stay out of responses.

This local exercise uses one operator with both test passwords in the same private file. The role tests demonstrate application and database isolation only. Real identity provisioning, audit visibility and live monitoring remain outside this approval.

### Verification on 2026-12-24

The isolated backend suite passed 18 tests, including database read and write denials. The frontend build and both preview tests passed. HTTPS checks matched the two source counts and missing-field totals to the pinned CSVs. Chrome verified the administrator cards, planner comparisons, sign-out, Back and session replacement. No live connectivity or customer entitlement was tested.
