# Risks, assumptions, issues and dependencies

| ID | Type | Item | Owner for proposed validation | Status |
|---|---|---|---|---|
| R-01 | Risk | Incomplete, stale, conflicting source evidence | Customer source owners / James Carter | Open; field rules and freshness required |
| R-02 | Risk | Connector access, contracts and latency | Engineering | Open |
| R-03 | Risk | AI unsupported conclusions or injection | Priya Sharma | Open; evaluation gates required |
| R-04 | Risk | Cross-tenant or role leakage | David Wilson | Open; mandatory security review |
| R-05 | Risk | Alert fatigue and misleading confidence | Product / customers | Open; risk policy validation |
| R-06 | Risk | Synthetic support contamination | PM | Strict evidence policy approved; enforce every analysis |
| R-07 | Risk | Stale or incompatible transferability inputs, double-counted obligations or unverified eligibility may cause unsafe donor-stock recommendations | Customer inventory/transport owners / James Carter | Open; approved rules, fresh evidence, invalidate/recheck, no automated action |
| R-08 | Risk | Saved private drafts/notes can expose restricted evidence or stale recommendations after permission changes or interrupted saves | David Wilson / James Carter / customer data owners | Open; minimal reference storage, re-authorisation, refresh, retention, version conflict and security tests (CR-004 Should) |
| R-09 | Risk | Excess navigation, context switching and repeated work can increase investigation effort | Emily / PM | Open; D-23 navigation approved; measure PX-001 TR-01/10 |
| R-10 | Risk | Information overload, steep learning curve and abandonment reduce eligible adoption | Emily / PM / customer ops | Open; validate task completion/meaningful repeat usage (PX-001 TR-02) |
| R-11 | Risk | Growing interface and integration complexity increases regression, deployment and support cost | James / PM | Open; reusable components/contracts, regression and support evidence (PX-001 TR-09) |
| R-12 | Risk | Replicating fixed demo accounts or per-store user secrets as customer/store count grows increases manual onboarding, rotation, offboarding and support burden; may leave stale or overbroad access | David Wilson / James Carter / PM | Open; P0 gate before further store/tenant access expansion; central identity, tenant/location grants, separately managed connector secrets, audited onboarding/revocation; PX-001 TR-11 / ENG-21 |
| A-01 | Assumption | Common problem across target customers | PM | Initial simulated discovery, validate broader market |
| A-02 | Assumption | Pilot timing/budget/capacity | Daniel Brooks / James Carter | Not committed |
| I-01 | Issue | Production baseline and financial attribution absent | Customer / Finance | Open; no proven savings |
| I-02 | Issue | Meridian shortage-only data, no whole investigation cohort | Customer | Open; request records, no generation |
| I-03 | Issue | Northstar blank/broken exception references and orphan/mismatched activity links | Customer/source owner | TD-002 raw rerun: 45 blank and 3 broken ticket exception links, 12 broken and 185 blank activity exception links, one orphan ticket and two ticket-shipment mismatches; retain flags, request clarification |
| D-01 | Dependency | Engineering/AI feasibility & integration design | James / Priya | Pending |
| D-02 | Dependency | Security/privacy review | David | Pending |
| D-03 | Dependency | UX and user testing | Emily Rodriguez | Direction signed off D-24; representative user/accessibility validation and detailed visual design pending |
| D-04 | Dependency | Sponsor investment and implementation decision | Daniel / Engineering | Pending; PM design-baseline approval completed 2026-12-21 |
| I-04 | Issue | Original Meridian donor and destination receipt evidence insufficient for transferability or complete receipt | Customer inventory/receiving / James | Unknown/unconfirmed; no positive recommendation or success notification; TD-002 GAP-05/06 |
| D-05 | Dependency | Actual customer source contracts and policies | James / source owners | TD-002 GAP-01–08 open; no actual customer contact or authorised source connection |
| D-06 | Dependency | Candidate architecture and local implementation preflight | PM / James / David | D-27 stack/backlog and bounded local implementation approved; tooling, identity and security validation pending |

[PX-001 product risk, evaluation and growth trace register](../07_KPI_and_Analytics/PRODUCT_RISK_EVALUATION_TRACE_REGISTER.md) links risks to goals, future instrumentation, evaluation and remediation. All live metrics unknown; no outcomes asserted.


[Technical source audit and gap register](../../docs/engineering/SOURCE_FEASIBILITY_AUDIT.md); [ADR-001](../../docs/engineering/ARCHITECTURE_PROPOSAL.md); [BL-001](../../docs/engineering/DEVELOPMENT_BACKLOG.md).
