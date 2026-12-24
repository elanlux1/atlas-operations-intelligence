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

**Accepted by the PM on 2026-12-24 (D-34).** The PM confirmed side-by-side comparison worked.

To repeat the walkthrough, refresh the [local planner](https://127.0.0.1:8443/) in the dedicated Chrome window or run `python3 scripts/d31.py open` from the repository root. Use the existing password and SKU in `.secrets/d31/access.txt`. Sign in and select **Search**, **Next**, **Investigate observation**, then **Compare observations**. The selected observation appears first. Use **Return to search** to restore the previous result. See the [local lifecycle](../reviews/D31-DEMO.md#local-lifecycle) for start and stop instructions.

Start on page two of the accepted lookup. Open that observation, compare it with the first and confirm each source ID stays with its own quantity and time. Return to page two without repeating the search. Sign out and confirm Back reveals no results.

This increment covers the inventory path of FR-003–007 and FR-012 only. Northstar episodes, shipment and ticket links require their own scope and evidence. No drafts, cross-store lookup, stock transfers, recommendations or source writes.

## Verification · 2026-12-23

The API and frontend agents implemented the scoped investigation read and comparison UI. The lead integrated the planner and extended the HTTPS and browser checks. No change to the original files, role assignments or ordinary preview.

- All eight source checksums matched the pinned manifest. Across 1,125 Meridian rows, source type plus record ID was unique and each store/SKU pair had at most two rows. No blank stock quantities or snapshot timestamps were found. Missing-value and ambiguous-record scenarios remain unverified against original data.
- The backend security suite passed all 15 tests, Ruff and strict type checking. The frontend build passed lint, TypeScript checks and both preview tests.
- Run `python3 scripts/check-d31.py` before user review only. It invalidates the existing login. HTTPS checks verified both selection orders, exact six-field responses, a single observation without a comparison, an out-of-store record, mismatched identifiers, CSRF and signed-out denials.
- Chrome verified the original values in both card positions, return to page two with the SKU and keyboard focus restored, sign-out followed by Back, and clearing on session replacement. Headless Chrome initially backgrounded the page and the application hid its data. Tests now emulate foreground focus. No production trust or accessibility certification is implied.
