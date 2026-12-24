# ENG-05 · Historical evidence and evaluation

Design v1 · 2026-12-24 · FR-004–007 and FR-010 · Fictional simulation

The [backlog](DEVELOPMENT_BACKLOG.md) calls for a deterministic evaluation contract. This design leaves the D-34 planner unchanged. It grants no additional reads. No customer rule version is available.

## Backend and presentation contract

After authorisation, call `evaluate(subject, evidence, policy, as_of)`. Derive tenant and location from the authenticated grant and recheck each record against it. Reject denied or mismatched subjects before returning any result, reason or reference. Never use a client-supplied policy.

- A subject identifies the question, SKU and store or the authorised episode. Evidence references bind the source kind, original identifier and field to a pinned import. Keep file hashes and row ordinals internal.
- Resolve an approved policy by tenant, question, field or event, effective interval and version. Require a unique applicable version. It defines required inputs, units, comparability, authority, freshness and the predicate. No default winner or threshold.
- Return contract version, question, as-of time, nullable policy version, outcome, reason codes, evidence references, freshness and authority. Sort references by source kind, identifier and field. Identical inputs and versions must reproduce the result. Project only approved fields to any future view.

| First applicable condition | Outcome | Future display |
|---|---|---|
| Policy absent, ambiguous or inapplicable | `not_evaluated` | Evaluation unavailable. Show the policy gap. |
| Required evidence missing, incompatible, stale or unresolved under policy | `unknown` | Explain which input prevented a decision. |
| All checks passed and predicate false | `no_match` | Rule ran and found no match. |
| All checks passed and predicate true | `match` | Show the rule version and supporting evidence. |

Only the first outcome is available for shortage evaluation today. Never count either of the first two as evaluated coverage. Preserve multiple gaps even when the first condition determines the outcome.

Freshness is unknown without a valid source time, timezone, evaluation instant and approved age rule. Reject future times for freshness evaluation. Apply the policy's boundary convention to elapsed time. Import time cannot substitute for observation time. Resolve authority separately per field or event. Keep conflicting values visible within scope even when authority is known.

## Evidence mapping

For both Meridian shortage files, use the [manifest](../../backend/sources.json) key as `kind` and `case_id` as `source_id`. Preserve `sku_id`, `store_id`, `system_stock_units` and `inventory_snapshot_at` as recorded. Blank quantities and times remain null. Two observations can be compared visually. Differences alone establish neither a discrepancy between equivalent measures nor a current shortage.

For private Northstar checks, resolve each nonblank foreign key against its named target within tenant. Distinguish blank, absent target and resolved target. Compare shipment IDs independently on resolved links. Retain the original references and prohibit automatic reassignment.

| Existing [history checks](../../backend/test_history.py) | Resolved | Blank | Broken | Shipment disagreements within resolved |
|---|---:|---:|---:|---:|
| tickets.exception_id | 1121 | 45 | 3 | 0 |
| investigation_events.exception_id | 5202 | 185 | 12 | 2 |
| investigation_events.ticket_id | 5398 | 0 | 1 | 2 |

These are link counts. A single event can participate in multiple checks. Never expose Northstar evidence or totals to the Meridian planner.

## Verification and dependencies

- Replay the existing Meridian selection in both orders. Preserve each reference and its own snapshot. With no approved rule, expect `not_evaluated`, absent policy version and unknown authority and freshness. A single observation cannot supply a second comparison.
- Repeat scoped denials and session loss checks before any UI integration. No evaluation metadata may survive access loss.
- Verify the private link counts above against the pinned import. Keep unresolved links separate from source authority decisions.
- Request the [audit inputs](SOURCE_FEASIBILITY_AUDIT.md) from source owners for shipment and ticket identity (GAP-01–03), stock definitions, demand, transfer eligibility and receipt proof (GAP-04–06), and permissions and timing (GAP-07). Obtain approved versioned rules and admissible examples before testing evaluated outcomes. Leave unsupported paths unverified.

## Local implementation · 2026-12-24

[assess_shortage](../../backend/evaluation.py) implements the missing-policy path privately. The caller must supply trusted historical rows, an active server grant and an offset-aware evaluation time. It reuses the search projection checks and rejects empty, duplicate or mixed-scope selections without a result. The internal references retain the manifest digest and row ordinal. They must stay off the wire.

[Rollback tests](../../backend/test_evaluation.py) use original Meridian rows for a pair in both orders, a singleton and scope denials. Missing quantities and times have no original test examples. No policy registry, live freshness computation, evaluated outcome or public route is enabled. The planner explains these fixed limitations independently of this internal result.
