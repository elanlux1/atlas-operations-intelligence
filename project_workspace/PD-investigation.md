# PD-investigation
Reusable product discovery investigation playbook

## Scope and guardrails
Use separately for each customer. Record source, extraction timestamp, observation window (Northstar: 90 days), timezone, data owner and whether synthetic or actual. Never treat synthetic data as customer evidence. Preserve originals; document decisions and missing evidence. Read actual tables and reconcile totals.

## Steps
1. Interview operations, customer service, finance and contracts. Capture shipment volume, exception workflow, systems, ownership, severity, active work, waiting time, complaints, SLA and financial impact. Separate internal and external discovery.
2. Request shipments, exceptions, tickets, status history, reopen events, investigation events, penalties, compensation, communication history, SLA rules and financial approvals. Record schema and field meanings.
3. Profile row counts, unique keys, blanks, categories, timestamps and inconsistent labels. Validate shipment/exception/ticket links and same-shipment consistency. Investigate missing and broken links without silently repairing them.
4. Identify overlapping duplicate investigations versus post-resolution repeat work. Compare timestamps, exception episode, category, parent link and activity. Exclude confirmed later duplicates; flag probable duplicates and run sensitivity. Keep new episodes separate.
5. Define reopening denominator: tickets created within observation window, resolved with adequate follow-up (Northstar 14 days), excluding confirmed duplicates. Numerator: unique eligible tickets with valid Reopened transition within fixed follow-up. Match event timestamp, sequence, prior resolution and status history. Compare extraction-wide and fixed-window rates with/without probable duplicates. Test earliest Resolved timestamp sensitivity. Do not copy Northstar thresholds without customer agreement.
6. Profile raw reopening reasons and confidence. Map synonyms, preserve Unknown and blanks. Compare reason, trigger, comments, preclosure and reopening logs; copied comments are not independent evidence. Assess closure readiness and preventability separately; compare reopened and nonreopened cohorts without claiming causation.
7. Measure active rework minutes from reopening to next resolution, deduplicate activity IDs, separate waiting and elapsed time. Report staff capacity using customer-approved hourly cost; not cash savings. Investigate new-ticket repeat work separately using same exception, parent or continuation link.
8. Validate financial IDs, links, amounts, currency and dates. Reconstruct exception, ticket creation, closure, reopening, SLA breach, obligation and approval timeline. Distinguish obligation from approval date. Classify pre-existing, original shipment, potential reopening-related, shared or unknown. Check original complaints, communication content and actual deadlines, contractual clauses, approval rationale and ledger transaction IDs. Never infer causation from timing alone. Avoid double counting. Require Finance confirmation before savings claims.
9. Report counts, denominators, evidence references, uncertainty, limitations and open actions. Compare customer findings only after harmonizing definitions. Test rule-based alternatives before proposing AI. Prioritize product hypotheses based on verified pain, frequency, impact and feasibility. Obtain stakeholder approval before MVP commitments.

## Northstar current checkpoint
Reported fixed 14-day reopening baseline 114/1000 = 11.4%; 150 valid events across 120 tickets through extraction; reported active rework 162.2 hours. Financial records CAD 18,400 penalties + 6,200 compensation = 24,600 gross recorded, subject to ledger reconciliation. Preliminary categories: 5,700 pre-existing, 1,800 likely original shipment, 2,850 potential reopening-related, 7,300 shared, 6,950 unknown. Five priority financial records: PEN-008, CMP-001, CMP-005, CMP-006, CMP-007. PEN-008 and CMP-005 share ticket 104417. No confirmed savings. New evidence CSVs are synthetic summaries/request registers, not independent evidence. Outstanding: original communication and contract clauses, transaction IDs, source verification, compensation master links, timestamp sensitivity, repeat-investigation metric. Do not mark discovery complete until limitations are accepted or resolved.

## Reuse instruction
For customer 002 and 003, execute steps 1–9 against their own source files, generate a customer-specific evidence register and decision log, and compare results with Northstar. Never reuse Northstar records as another customer's data.

## 2026-12-18 policy and product-definition checkpoint

The prior discovery-next-step recommendations are historical. The user has now approved strict use of existing discovery/customer-supplied operational data only, superseding any earlier synthetic-support authorisation. No generated source histories or fabricated missing investigations may be used to establish facts, metrics or recoverable costs. If data is missing, document the gap and request customer-provided records. Existing discovery inputs are synthetic because the project is fictional; they are fixed inputs, not actual customer evidence. MVP scope approved in the simulation; PRD v1.0 draft formal review and technical discovery pending. See [data provenance](00_Project_Governance/DATA_PROVENANCE.md).


## 2026-12-21 checkpoint
PRD v1.0 formally approved by the PM for UX design and technical discovery only. No changes to data admissibility or unresolved discovery findings.
