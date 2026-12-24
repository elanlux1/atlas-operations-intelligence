# ENG-02 local permission review

**Proposal for private tests only.** No user grants, customer entitlement or data-serving approval. All companies and people are fictional. Deny every action outside the test scope below, including writes, export and access to raw evidence. The [access gate](LOCAL_SECURITY_REVIEW.md) remains closed.

| Role | Northstar | Meridian | Future action requiring review |
|---|---|---|---|
| Operations Coordinator | Deny | Deny | Read scoped shipments, tickets and verified episode links |
| Inventory Planner | Deny | Private tests only, explicit stores | Review the historical stock reads below for local use |
| Operations Manager | Deny | Deny | Triage within approved locations |
| Customer Service Agent | Deny | Deny | Read approved status fields only |
| System Administrator | Deny | Deny | Read redacted source health and audit metadata |

## Private test boundary

For Meridian planner tests, require an enabled grant for the requesting principal and exact `store_id`. Allow exact `sku_id` search and exact `source_id` detail within that scope. Apply the store check independently to every result. An absent, disabled or out-of-scope grant must reveal no record or existence information.

The [private.stock projection](../../backend/002_access.sql) covers the original proactive and reactive Meridian shortage files. Its fields are `tenant`, `store_id`, `sku_id`, `system_stock_units`, `inventory_snapshot_at`, `kind`, `source_id`, `ordinal`, `sha256` and `imported_at`. Stock is historical. Import time does not establish freshness. No current stock, transferability or receipt conclusion follows.

The [application policy](../../backend/permissions.py) maps search to the SKU and detail to the source ID. After validating the full observation, private Search returns only `sku_id`, `store_id`, `system_stock_units`, `inventory_snapshot_at`, `kind` and `source_id`. Private detail additionally includes `ordinal`, `sha256` and `imported_at`. Both omit the tenant. A wrong store, mismatched key, unexpected field, unrecognised source fingerprint or ambiguous detail denies the whole result. The application still relies on the database for accurate row content and principal binding.

## Review checklist

Record the approving owner, individual account, tenant, role, allowed actions, field list, exact locations, effective period, grant version and revocation owner in a restricted system before provisioning. Keep credentials and personal information out of Git. Require independent database and application grants. Review changes again on reassignment and immediately revoke superseded sessions.

## Pending approvals

- PM and customer data owners must approve each tenant, role, action, field and store mapping. Northstar location entitlements remain unknown.
- Customer IT and Security must approve identity, provisioning, revocation, session controls, audit protection, encryption and retention under [GAP-07](SOURCE_FEASIBILITY_AUDIT.md).
- Engineering must document negative tests and outstanding coverage gaps for Security and PM review before any data-serving route opens. Overlapping tenant IDs require authorised evidence.

## Verification on 2026-12-23

Security/QA drafted this matrix. The engineering lead implemented the policy and ran `./scripts/security-check.sh`. Ruff passed, strict mypy passed on 12 files and all 13 tests passed in 29.941 seconds. The HTTP test exercised 36 combinations across two tenants, five roles plus an unknown role, and three actions (search, detail and admin). Only the two scoped Meridian planner reads succeeded. Separate checks rejected mixed-store results, mismatched identifiers and empty grants using existing observations. The disposable database and network were removed.
