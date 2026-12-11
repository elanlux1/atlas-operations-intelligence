# DR-003: Standard list of reopening reasons

| Item | Detail |
|---|---|
| Project | Atlas Operations Intelligence (fictional portfolio simulation) |
| Customer | Northstar Distribution (fictional) |
| Status | Approved (taxonomy; findings pending source verification) |
| Date | 2026-12-11 |
| Depends on | DR-001, DR-002 |
| Files used | `reopen_events.csv`, `Northstar_reopening_eligibility_register.csv` |
| Mapping table | `DR-003_reason_mapping_table.csv` |

> All data is synthetic. Nothing in this record is a customer-verified fact.

## 1. Why we need this

`reopen_reason` has 21 different raw values (20 on eligible tickets). Several are the same reason written differently,
and several are placeholders. Without a standard list, counts per reason are unstable and cannot be compared.

**Rule:** the raw data is never changed. The standard category is an added label, applied through the mapping table.

## 2. Standard categories

| Standard category | Plain meaning | Raw values mapped to it |
|---|---|---|
| **Incomplete resolution** | The fix did not solve the whole problem | Incomplete resolution · Incomplete Resolution · incomplete fix |
| **Premature closure** | The ticket was closed before the outcome was confirmed | Premature closure - awaiting carrier · Premature Closure |
| **Incorrect root cause** | The wrong cause was recorded | Incorrect root cause · Wrong root cause |
| **Customer not updated** | The customer was not told the outcome | Customer not updated · Customer Not Updated |
| **Carrier info changed after closure** | The carrier sent new information after closure | Carrier info changed after closure |
| **Customer disputed POD** | The customer disputed the proof of delivery | Customer disputed POD · POD disputed |
| **Conflicting WMS/TMS data** | The warehouse and transport systems disagree | Conflicting WMS/TMS data · WMS/TMS mismatch |
| *Placeholder* | No real reason given | Other · other · Unknown · unknown · TBD · N/A |
| *Missing* | Field left empty | *(blank)* |

**Mapping decisions:**
1. Only spelling, capitalisation and clear synonyms are merged.
2. **Incomplete resolution** and **Premature closure** are kept **separate**. They overlap, but they describe different
   failures: a fix that was not enough vs. a ticket closed before the answer arrived. Merging them would hide that difference.
3. "Other" is treated as a placeholder under the documentation rule; supporting evidence may be reviewed separately.

## 3. When a reason counts as documented

A reopening event has a **documented reason** only if:
- its standard category is one of the seven real categories (not Placeholder or Missing), **and**
- `reason_confidence` is `High` or `Medium`.

Recognisable reasons with `Low` confidence count as **insufficiently documented**.

## 4. Coverage on eligible tickets (150 valid reopening events)

| Documentation status | Events | Share |
|---|---|---|
| Documented | 90 | 60.0% |
| Recognisable reason, Low confidence | 10 | 6.7% |
| Placeholder | 28 | 18.7% |
| Missing | 22 | 14.7% |
| **Not documented (total)** | **60** | **40.0%** |

At ticket level: of the 120 reopened tickets, **76** have at least one documented reopening reason and
**44 (37%) have no documented reason at all**.

## 5. Out of scope

- Verifying whether the agent's reason is actually correct.
- Assigning reasons to undocumented events. Any future suggestion (for example from investigation notes) must be
  labelled as inferred and reviewed by a person.

## 6. Reported findings and next steps

Of 90 documented events, 36 were incomplete resolution, 15 incorrect root cause, 12 customer not updated, 10 premature closure, 8 carrier information changed, 5 conflicting WMS/TMS data and 4 customer disputed POD. The first four categories account for 73/90 (81.1%), not 79%. These are potentially addressable operational issues, not proof of agent responsibility. Including six low-confidence carrier-change events would move that category to third if other counts were unchanged. Trigger agreement supports internal consistency, not verified causation. Event-level confidence, triggers and ticket coverage remain pending independent source verification. A closure-quality check and structured reason capture are product hypotheses; cost and effectiveness are unvalidated. Retain an Unknown option rather than forcing unsupported labels. Next: review the 60 insufficiently documented events against comments, investigation activities and status history without modifying source records.
