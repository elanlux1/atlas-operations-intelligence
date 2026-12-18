# Source restoration and verification: 2026-12-18

This is an audit of existing saved simulation data, not a new operational dataset. Recovered files were transferred as exact bytes; SHA-256 recorded below.

| File | Records | Checks | SHA-256 |
|---|---:|---|---|
| Meridian reactive_disruption_stock_shortages.csv | 936 | 33 fields each, well-formed | 7e577fbfdebf9d5e3de550c468db43d88f9d9d0d3d2c021bac5c7e6b5ebfdcb5 |
| Meridian proactive_disruption_stock_shortages.csv | 189 | 33 fields each, well-formed | 19c7ae2b1018ea0c9bdc3de7e73092038aeedc7f4444a728e5cb9bc50b794b32 |
| Northstar exceptions.csv | 1865 | 10 fields each, unique nonblank exception IDs | 5793755fd864af7932eb263481c7fbb4eb2f35dd9551b81f14e1f8357fd7e515 |

Meridian 1,125 total; zero duplicate or blank case IDs; zero duplicate or blank shipment IDs; no overlap between proactive and reactive. All original records labelled Synthetic simulation. Northstar comparison of the supplied 1,169-row eligibility register to the exception master: 1,121 valid links, 45 blank, 3 broken, zero shipment-ID mismatches for valid links. Reopening reference recomputed using the existing eligibility and event-validation registers: A2 114/1000; B2 114/996; A1 120/1000; B1 120/996. Not a complete raw-source rerun.

The previous partial reactive revision remains in Git history; current file restored from the saved 936-row source. Original proactive file also retained as exact saved copy. Missing records must be requested from customers. Existing later generated Meridian 3,600-row master contains 2,475 designed rows and assumes one investigation per 1,125 shortage cases; it remains excluded from the repo's active inputs and analytic evidence. The Group A/B and consolidated synthetic scenario files are likewise excluded, preserved in saved files only. Do not interpret prior modelled costs or preventability as verified. Existing synthetic supporting histories already in Git are retained for audit only, subject to strict provenance policy.
