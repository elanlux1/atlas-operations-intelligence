# Review: PRD v0.1

**Reviewer:** Senior PM (mentor review)  
**Date:** 2026-12-09

## Strengths
- Clearly separates planning assumptions and estimates from approved requirements.
- The source-of-truth model (5.6) is the key insight: no single system is authoritative, so the authoritative source depends on the field.
- The AI guardrails separate verified, conflicting, missing, outdated and AI-generated information.
- Asks which functions genuinely need AI and which should use deterministic rules.

## Issues to address (priority order)
1. **Document type.** It's a discovery brief, not a PRD yet: no personas, user stories, scope or non-goals, or acceptance criteria. Version label is inconsistent (Draft 0.1 vs "V1").
2. **Contradiction in 4.2.** Atlas is a SaaS provider, yet "processes 18,000 shipments across three pilot customers". Northstar alone handles 12,000. Clarify what Atlas Operations does.
3. **Thin evidence.** Only 2 interviews, both with directors or VPs. No frontline users. Thomas is the buyer, not the user.
4. **No opportunity sizing.** For example, 2,160 exceptions × ~15 min ≈ 540 hrs/month (~3 FTE). Compare that with the CAD $450K budget.
5. **Timeline tension.** A 16-week pilot vs open-ended discovery. Needs a timebox, a decision date, and owners and dates for the next steps.
6. **Metrics.** Missing AI guardrail metrics (wrong-recommendation rate, recommendation acceptance, adoption). "Information reliability" is too vague to measure.
7. **Untestable requirements.** PR-05 and PR-07 need rewriting as job stories. Tag each requirement as deterministic or AI.

## Assigned for v0.2
Fix issues 1–4: add 2 personas (user + buyer), a non-goals list, a one-paragraph opportunity sizing, and fix the contradiction in 4.2.
