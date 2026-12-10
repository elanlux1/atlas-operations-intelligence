# Data Provenance Rules

Every metric, record and analytical output must identify its origin and evidence class.

## Required labels
1. Customer-reported
2. Internal stakeholder estimate
3. Derived calculation
4. Assumption / hypothesis
5. Synthetic
6. Unknown / TBD

## Rules
- Preserve the original value and unit when transcribing a stakeholder estimate.
- Record calculation formula, input values and date for derived metrics.
- Never promote an estimate to a verified baseline without source evidence.
- Synthetic records must include a clear synthetic indicator and must not imply real people, shipments or transactions.
- Unknown values remain null / TBD; do not fill gaps with plausible guesses.
- Distinguish active investigation time from waiting / elapsed time.
- Retain source IDs or evidence references in analytical outputs.
