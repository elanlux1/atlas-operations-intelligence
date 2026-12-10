# Data Provenance Rules

Every metric, record, requirement rationale and analytical output must identify its origin and evidence class.

## Required evidence classes
1. **Customer-reported:** statement from the simulated or future real customer; identify speaker, date/context and whether independently verified.
2. **Internal stakeholder estimate:** internal scenario stakeholder estimate; not system telemetry unless evidence is supplied.
3. **Derived calculation:** formula and all input values shown; retain the provenance of each input.
4. **Assumption / hypothesis:** planning assumption or proposition requiring validation.
5. **Synthetic:** generated sample record; clearly marked in file metadata and data fields.
6. **Unknown / TBD:** information not yet established; use null/TBD rather than inventing a value.

## Current project examples
- Northstar 12,000 shipments/month, 1,000 exceptions/month, 400 manual investigations/month, 22 minutes average active investigation and CAD $38/hour are customer-reported estimates from the simulation, not production exports.
- Atlas 18,000 shipments/month and 12% exceptions are internal stakeholder estimates; denominator/population basis requires clarification.
- 146.7 active hours/month and CAD $5,573 capacity equivalent are derived from Northstar estimates.
- 100 reopened cases × 15 minutes is hypothetical only.
- 72% first-time resolution and 25-to-5-minute lookup are illustrative ideas, not baselines.

## Rules
- Preserve original value, unit, wording and source reference when transcribing an estimate.
- Record formula, input values, assumptions and date for derived metrics.
- Never promote an estimate to a verified baseline without source evidence.
- Synthetic records must include `is_synthetic=true` or an equivalent explicit marker, a dataset-level notice and generated-data provenance. Do not imply real people, shipments or transactions.
- Unknown values remain null/TBD; do not fill gaps with plausible guesses.
- Distinguish event time, ingestion/received time, active investigation time and elapsed waiting time.
- Retain source IDs or evidence references in analytical outputs.
- Do not mix synthetic and real records in the same dataset without explicit separation and lineage.
