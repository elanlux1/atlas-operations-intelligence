# ENG-04 investigation workspace · approved local scope

2026-12-23 · Fictional local simulation · [D-32 acceptance](../reviews/D31-DEMO.md) · [BL-001](DEVELOPMENT_BACKLOG.md) · [PRD v1.4](../prd/PRD.md)

**D-33.** The PM approved implementation of a read-only Meridian investigation view and comparison for the same simulated planner, assigned store, exact SKU and six fields as D-31. This supersedes the earlier exclusion of inventory detail for this specific workflow. PM acceptance of the implementation remains separate.

## Implementation sequence

1. **Verify scope and identity.** Confirm the selected observation is uniquely identified by source type and source record ID within the authorised SKU and store. Use only the original Meridian files. Block ambiguous or missing matches.
2. **Open an investigation from Search.** Recheck the session, action and database grant on every read. Show the selected observation’s SKU, store, historical system stock units, snapshot time, source type and record ID. Keep internal metadata private.
3. **Compare observations.** Keep both source records distinct. Lead with any missing evidence or differing recorded values and show each snapshot time alongside its quantity. A difference across times alone cannot establish a discrepancy, cause or current availability. Show unknown for absent values.
4. **Return to Search.** Restore the query, page and keyboard focus after revalidation. Clear observations on access loss. Keep identifiers out of URLs and browser storage.
5. **Verify and demonstrate.** Compare all six values against the originals. Test a real out-of-scope identifier, denied access, session rotation, Back and sign-out. Use existing evidence for missing or ambiguous cases and report gaps where unavailable.

## PM acceptance exercise

Start on page two of the accepted lookup. Open that observation, compare it with the first and confirm each source ID stays with its own quantity and time. Return to page two without repeating the search. Sign out and confirm Back reveals no results.

This increment covers the inventory path of FR-003–007 and FR-012 only. Northstar episodes, shipment and ticket links require their own scope and evidence. No drafts, cross-store lookup, stock transfers, recommendations or source writes.
