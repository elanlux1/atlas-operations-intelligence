# Data provenance and admissibility policy

**Approved user constraint: only existing discovery data or data obtained from the customer may be used. Do not generate operational data to fill missing evidence.** This is a fictional simulation, so original discovery files are already labelled synthetic; they are the fixed inputs for learning, not real customer data.

| Evidence class | Treatment |
|---|---|
| Existing original discovery data | Preserve unchanged; permitted for simulation analysis with lineage and limitations |
| Customer-supplied operational data (if obtained in a real engagement) | Validate authorisation, extraction, schema, completeness and lineage before analysis |
| Stakeholder-reported estimate | Record as stated; not a measured baseline |
| Derived analysis | Reproducible calculation from admissible records; cite source, cohort, unit and method |
| Assumption/hypothesis | Clearly label, never fill missing observed facts |
| Designed synthetic supplemental data / fabricated cases | **Excluded from evidence, metrics, root-cause, preventability, recoverability and value claims** |
| Unknown/missing | Leave unknown and request customer evidence |

No new synthetic operational records, surrogate master population, made-up timestamps, transactions or retrospective "supporting evidence." Do not silently impute, alter source records or invent a denominator. Preserve prior generated artefacts as clearly labelled historical exercises only; do not use them in case conclusions. The 3,600-row Meridian master and Group A/B fabricated histories are excluded, not published as active evidence. Original 1,125 shortage cases are not a complete investigation population.

Before each investigation: identify source, owner, extraction window, access permission, original filename, checksum, record count, key/relationship checks, missingness and admissibility. If data is insufficient, document gap and pause the unsupported conclusion; ask for customer records. Distinguish active time, waiting and elapsed time. All production-like claims must have source references.

For requirements/UX and test planning, define acceptance conditions without presenting invented test cases as operational evidence. No data generation is authorised by this policy.
