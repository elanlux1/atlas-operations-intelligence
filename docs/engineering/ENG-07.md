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
