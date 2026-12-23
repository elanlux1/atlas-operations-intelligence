-- Private local migration, once per isolated security database.
-- Grant membership to a dedicated writer identity only after review.
CREATE ROLE atlas_audit_writer NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE SCHEMA atlas_audit;
REVOKE ALL ON SCHEMA atlas_audit FROM PUBLIC;

CREATE TABLE atlas_audit.events (
    at timestamptz NOT NULL,
    actor text NOT NULL CHECK (actor = 'anonymous' OR actor ~ '^[0-9a-f]{32}$'),
    tenant text CHECK (tenant IN ('northstar', 'meridian')),
    version integer CHECK (version > 0),
    action text NOT NULL CHECK (action IN (
        'provision', 'change_grant', 'revoke', 'login', 'logout', 'throttle',
        'principal', 'authenticate', 'search', 'detail', 'admin', 'unsupported'
    )),
    allowed boolean NOT NULL,
    correlation_id text PRIMARY KEY CHECK (correlation_id ~ '^[0-9a-f]{32}$'),
    CHECK ((actor = 'anonymous' AND tenant IS NULL AND version IS NULL AND NOT allowed)
        OR (actor <> 'anonymous' AND tenant IS NOT NULL AND version IS NOT NULL))
);
REVOKE ALL ON atlas_audit.events FROM PUBLIC;
GRANT USAGE ON SCHEMA atlas_audit TO atlas_audit_writer;
GRANT INSERT ON atlas_audit.events TO atlas_audit_writer;
