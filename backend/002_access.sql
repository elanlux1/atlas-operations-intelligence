-- Single application in a disposable, offline transaction following 001.
-- Fail on pre-existing roles or schema. No login, password or user grant here.
CREATE ROLE atlas_projection_owner NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE ROLE atlas_planner NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE SCHEMA private;
REVOKE ALL ON SCHEMA private FROM PUBLIC;

CREATE TABLE private.access_grant (
    principal regrole NOT NULL,
    tenant text NOT NULL CHECK (tenant = 'meridian'),
    location text NOT NULL CHECK (btrim(location) <> ''),
    enabled boolean NOT NULL DEFAULT true,
    PRIMARY KEY (principal, tenant, location),
    CHECK (principal <> pg_catalog.to_regrole('atlas_planner'))
);

-- A security-barrier view uses its non-owner reader role for underlying
-- permissions and policy selection. CURRENT_USER in policy expressions still
-- identifies the invoking role. No caller-supplied scope variables are read.
GRANT USAGE ON SCHEMA evidence, private TO atlas_projection_owner;
GRANT SELECT ON private.access_grant TO atlas_projection_owner;
GRANT SELECT (tenant, kind, source_id, ordinal, fields)
    ON evidence.record TO atlas_projection_owner;
GRANT SELECT (tenant, kind, sha256, imported_at)
    ON evidence.source TO atlas_projection_owner;

ALTER TABLE evidence.record ENABLE ROW LEVEL SECURITY;
CREATE POLICY planner_scope ON evidence.record
FOR SELECT TO atlas_projection_owner USING (
    tenant = 'meridian'
    AND kind IN ('proactive_disruption_stock_shortages', 'reactive_disruption_stock_shortages')
    AND EXISTS (
        SELECT 1 FROM private.access_grant g
        WHERE g.principal = pg_catalog.to_regrole(pg_catalog.quote_ident(current_user))
          AND g.enabled
          AND g.tenant = record.tenant
          AND g.location = record.fields->>'store_id'
    )
);

CREATE VIEW private.stock WITH (security_barrier = true) AS
SELECT r.tenant, r.fields->>'store_id' AS store_id, r.fields->>'sku_id' AS sku_id,
       nullif(r.fields->>'system_stock_units', '') AS system_stock_units,
       nullif(r.fields->>'inventory_snapshot_at', '') AS inventory_snapshot_at,
       r.kind, r.source_id, r.ordinal, s.sha256, s.imported_at
FROM evidence.record r
JOIN evidence.source s ON s.tenant = r.tenant AND s.kind = r.kind;

GRANT CREATE ON SCHEMA private TO atlas_projection_owner;
ALTER VIEW private.stock OWNER TO atlas_projection_owner;
REVOKE CREATE ON SCHEMA private FROM atlas_projection_owner;
GRANT USAGE ON SCHEMA private TO atlas_planner;
GRANT SELECT ON private.stock TO atlas_planner;
