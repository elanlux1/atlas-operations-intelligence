-- Disposable, offline provisioning only. No joins or grants on evidence.
CREATE ROLE atlas_health_reader NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE SCHEMA atlas_health;
REVOKE ALL ON SCHEMA atlas_health FROM PUBLIC;
CREATE TABLE atlas_health.summary (
    kind text PRIMARY KEY CHECK (kind IN (
        'proactive_disruption_stock_shortages', 'reactive_disruption_stock_shortages'
    )),
    imported_at timestamptz NOT NULL,
    rows integer NOT NULL CHECK (rows > 0),
    missing_stock integer NOT NULL CHECK (missing_stock BETWEEN 0 AND rows),
    missing_snapshot integer NOT NULL CHECK (missing_snapshot BETWEEN 0 AND rows)
);
REVOKE ALL ON atlas_health.summary FROM PUBLIC;
GRANT USAGE ON SCHEMA atlas_health TO atlas_health_reader;
GRANT SELECT (kind, imported_at, rows, missing_stock, missing_snapshot)
    ON atlas_health.summary TO atlas_health_reader;
