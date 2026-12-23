# ENG-03 search readiness · 2026-12-23

**Closed for data access.** PM approval covers execution with the existing gate.
The [permission matrix](LOCAL_PERMISSIONS.md) allows only private Meridian planner
tests with an exact SKU and an explicitly granted store. All organisations are fictional.

## Screen 1 acceptance criteria

Following [Flow B](../../project_workspace/08_Product_Design_and_Workflows/UX_DESIGN_BRIEF.md)
and [FR-002](../prd/PRD.md#fr-002-search-by-operational-and-inventory-identifiers-must-mvp-01),
start at Search. Label the identifier type and value. Match exact IDs only.
Offer shipment, exception, ticket, SKU, store or warehouse according to grants
and source coverage. Support optional location or SKU refinement for inventory
once approved. Never infer warehouse coverage or use a tenant-wide default.

- Validate required fields before submission. Announce loading and result status.
  Use the same message for no match and denied access. Clear prior results on
  search, logout, revocation and failure. Revalidate on browser return.
- Apply database scope and field permissions before pagination. Use a stable
  unique source order, bound page size and recheck grants on every page.
  Offer keyboard-accessible previous and next controls. Preserve selection
  when returning from an authorised investigation.
- Show each historical observation separately with SKU, location, source ID,
  source system, snapshot time and source-defined measure and units. Keep
  ingestion time separate. Label absent values unknown. Preserve recorded zero.
  System stock cannot establish availability, currency or transferability.

## Release blockers

PM and customer owners must supply approved roles, actions, fields, stores and
Northstar location mappings. Customer IT and Security must review identity,
revocation, session controls, encryption, audit storage and retention.
See the [security review](LOCAL_SECURITY_REVIEW.md). Require authorised evidence
for overlapping identifiers and linked-record isolation. Test revocation between
pages, browser history, keyboard focus and screen reader announcements before
sign-off. No positive coverage inferred from missing evidence.

## Local verification

The default importer image failed strict mypy on null bytes in Uvicorn.
A separate clean build with pinned requirements passed Ruff, strict mypy
on 12 files and all 13 isolated tests. The runner removed the test database
and network. The original image tag was left unchanged. To reproduce locally
with a disposable database, run from the repository root with Docker available.

```sh
docker build --no-cache -t atlas-eng03-check .
ATLAS_TEST_IMAGE=atlas-eng03-check ./scripts/security-check.sh
docker build -t atlas-eng03-preview frontend
```

The frontend build passed both tests. The disconnected React preview covers
disabled, loading, empty and unavailable states in static markup only. It is
included at / in the local web image with disabled controls. Only the closed state is served. The [closed preview browser check](../reviews/ENG-03-ACCESS.md) passed. Authenticated browser validation and integrated search remain pending. The private checks do not approve any real accounts.
