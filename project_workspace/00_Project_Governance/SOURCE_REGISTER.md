# Source register

| ID | Source | Evidence class / current state |
|---|---|---|
| SRC-001 | Simulated Michael Chen interview | Internal estimates; separate |
| SRC-002/003 | Simulated Thomas Anderson interviews | Customer-reported simulation estimates |
| SRC-004 | Northstar existing shipment, exception, tickets and event data | Fixed original simulation inputs; exceptions master restored; data-quality gaps retained |
| SRC-005 | Later synthetic support files/scenarios | Excluded from independent evidence; preserve history only |
| SRC-006 | Meridian proactive/reactive original shortage records | Fixed existing simulation inputs: 189 + 936 = 1,125; validated row shape and key uniqueness |
| SRC-007 | Simulated Meridian stakeholder estimates | 3,600 total investigations, 35% proactive; not validated by shortage-only data |
| SRC-008 | Northstar duplicate, eligibility, event validation and evidence registers | Derived analytical artifacts; original source and independent corroboration limitations apply |
| SRC-009 | Decision records DR-001/002/003 | Approved simulation analysis methods, not production facts |

See [source restoration checks](../04_Customers/SOURCE_RESTORATION_2026-12-18.md). No source represents a live production system.


2026-12-23: [TD-002 original source audit](../../docs/engineering/SOURCE_FEASIBILITY_AUDIT.md) rechecked all eight original CSVs at pinned commit (58,114 Northstar records of varying grains and 1,125 Meridian shortage cases). Exact allowlist for initial runtime; retain all generated/derived registers separately with their evidence limitations. Source contracts, authority, live freshness/current inventory, actual donor/receipt evidence and access remain pending.
