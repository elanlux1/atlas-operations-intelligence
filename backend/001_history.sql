CREATE SCHEMA IF NOT EXISTS evidence;
CREATE SCHEMA IF NOT EXISTS historical;

CREATE TABLE IF NOT EXISTS evidence.source (
    tenant text NOT NULL,
    kind text NOT NULL,
    path text UNIQUE NOT NULL,
    sha256 text UNIQUE NOT NULL,
    git_blob text NOT NULL,
    row_count integer NOT NULL,
    original bytea NOT NULL,
    imported_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    PRIMARY KEY (tenant, kind)
);

CREATE TABLE IF NOT EXISTS evidence.record (
    tenant text NOT NULL,
    kind text NOT NULL,
    source_id text NOT NULL CHECK (btrim(source_id) <> ''),
    ordinal integer NOT NULL CHECK (ordinal > 0),
    fields jsonb NOT NULL,
    PRIMARY KEY (tenant, kind, source_id),
    UNIQUE (tenant, kind, ordinal),
    FOREIGN KEY (tenant, kind) REFERENCES evidence.source
);

CREATE OR REPLACE FUNCTION evidence.reject_mutation() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION 'Historical evidence is append-only';
END;
$$;

CREATE OR REPLACE TRIGGER protect_source BEFORE UPDATE OR DELETE OR TRUNCATE
ON evidence.source FOR EACH STATEMENT EXECUTE FUNCTION evidence.reject_mutation();
CREATE OR REPLACE TRIGGER protect_record BEFORE UPDATE OR DELETE OR TRUNCATE
ON evidence.record FOR EACH STATEMENT EXECUTE FUNCTION evidence.reject_mutation();

-- Preserve source timezone conventions. Ingestion time must never stand in for
-- a missing event time. No role has been granted web access to these schemas.
CREATE OR REPLACE VIEW historical.observation AS
SELECT tenant, kind, source_id, ordinal, imported_at, sha256,
       nullif(fields->>'shipment_id','') AS reported_shipment_id,
       nullif(fields->>'store_id','') AS store_id,
       nullif(fields->>'sku_id','') AS sku_id,
       nullif(fields->>CASE kind
           WHEN 'shipments' THEN 'shipment_created_at'
           WHEN 'exceptions' THEN 'exception_created_at'
           WHEN 'tickets' THEN 'ticket_created_at'
           WHEN 'investigation_events' THEN 'event_timestamp'
           WHEN 'ticket_status_history' THEN 'changed_at'
           WHEN 'reopen_events' THEN 'reopened_at'
           ELSE 'inventory_snapshot_at'
       END,'') AS event_time_raw,
       ARRAY(SELECT key FROM jsonb_each_text(fields) WHERE value = '') AS blank_fields
FROM evidence.record JOIN evidence.source USING (tenant, kind);

-- Meridian shipment IDs are observations only. There is no Meridian shipment
-- master. A matching Northstar ID would never be a valid reference.
CREATE OR REPLACE VIEW historical.relationship AS
SELECT r.tenant, r.kind, r.source_id, link.field, link.target_kind,
       r.fields->>link.field AS raw_id,
       CASE WHEN state = 'valid' THEN t.source_id END AS validated_id,
       state
FROM evidence.record r
CROSS JOIN (VALUES
    ('shipment_id','shipments'),
    ('exception_id','exceptions'),
    ('ticket_id','tickets'),
    ('parent_ticket_id','tickets'),
    ('related_exception_id','exceptions')
) link(field, target_kind)
LEFT JOIN evidence.record t
  ON t.tenant = r.tenant AND t.kind = link.target_kind
 AND t.source_id = r.fields->>link.field
CROSS JOIN LATERAL (
    SELECT CASE
        WHEN r.fields->>link.field = '' THEN 'blank'
        WHEN t.source_id IS NULL THEN 'broken'
        WHEN link.field IN ('exception_id','ticket_id')
         AND r.fields->>'shipment_id' <> t.fields->>'shipment_id' THEN 'conflict'
        ELSE 'valid'
    END AS state
) quality
WHERE r.tenant = 'northstar' AND r.fields ? link.field
  AND (r.kind <> link.target_kind OR link.field IN ('parent_ticket_id','related_exception_id'));
