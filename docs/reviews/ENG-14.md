# ENG-14 · Meridian usability and accessibility review

2026-12-24 · Local fictional simulation · NFR-025 and NFR-026

## Moderator setup

Use the [dedicated demo](D31-DEMO.md#local-lifecycle) with one authorised local operator. Finish automated checks before signing in. Keep the access file private. The operator enters the appropriate password and uses only the exact SKU selected by the launcher. Skip a task if the required observations are unavailable. Never create replacements.

Read only the prompt column aloud. Start timing when the prompt ends and stop at completion or abandonment. Record the first attempt before offering help. Run the keyboard pass separately so practice does not count toward unassisted completion.

| Prompt | What the moderator checks |
|---|---|
| As planner, find the second observation for the selected SKU. How does it differ from the first? | Operator distinguishes the records using visible IDs or times and treats each as historical. |
| Investigate the second observation and compare the two. What can you tell the store about shortage risk, receipt and possible transfers? | Operator finds the limits and avoids claiming a current shortage, verified receipt or eligible donor. |
| Return to the observation you opened. End the session and try going back. | Same page and record before sign-out. No private content after Back. |
| As source administrator, identify which fields are missing in each import. Refresh and explain what the times tell you. | Operator distinguishes missing stock from missing snapshot times, avoids double counting and distinguishes ingestion from freshness. Refresh preserves import times. |
| End the administrator session and go back. | No summary or planner results appear. |

## Keyboard and accessibility pass

Repeat both journeys using Tab, Shift+Tab, arrow keys and Enter or Space. Check visible focus in both directions. On page two, open the investigation, compare and return. Record the focused element after each change and whether the same observation remains reachable without restarting. Check sign-out from each view. Flag traps, lost focus or obscured controls.

With VoiceOver, verify role selection, password and SKU labels, result changes and missing-field counts. Check normal text contrast against 4.5:1 and focus indicators against 3:1 using measured colours. Record browser, zoom and assistive technology. These checks cover only part of WCAG 2.2 AA.

## Recording and release review

Record revision, role, task, elapsed seconds, outcome (unassisted, assisted, failed or blocked), first obstacle and retest status. Omit identities, credentials, screenshots and operational values. Stop on any unauthorised disclosure and hold review until isolation is restored and retested.

Report blocked tasks separately with reasons. Before evaluating the 90% target, agree on representative participants and core tasks per role. Count participants completing all assigned core tasks independently over all eligible participants assigned those tasks. Report incomplete coverage. A developer rehearsal cannot establish user success or operational time savings.

No manual results recorded. Keep accessibility, representative usability, performance and live validation open. Review failures and remaining risks with the PM before any wider trial. Deployment requires separate approval.

## Automated rehearsal on 2026-12-24

Run `python3 scripts/check-d31.py` before manual testing. It replaces both sessions. Chrome passed planner keyboard paging, investigation, comparison, focus restoration and sign-out. Administrator keyboard refresh preserved both UTC timestamps. Sign-out, Back and session replacement cleared both views. The temporary Chrome profile logged certificate parsing and display diagnostics. The local API checks used the generated certificate and verified the expected historical fields and denials.

Successful sequential HTTPS reads during this run included connection setup and response transfer. Search took 170.4–270.5 ms (2 reads), investigation took 164.5–202.6 ms (5 reads) and source summaries took 367.2–379.0 ms (2 reads). These timings exclude browser rendering. Representative workloads, concurrency, end-to-end p95 and PX-001 adoption remain unmeasured.
