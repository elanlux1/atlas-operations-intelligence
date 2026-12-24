# Meridian inventory search · PM walkthrough

**Accepted by the PM under D-32, 2026-12-23.** [D-31](ENG-03-ACCESS.md#d-31-local-simulation-approval) covers one simulated planner, one store and an exact SKU lookup. All companies and people are fictional.

## Try the running demonstration

1. From the repository root on the local Mac, run `python3 scripts/d31.py open`. This opens a temporary Chrome profile for https://127.0.0.1:8443 with an exception limited to this demonstration’s certificate key. No system trust changes are required. The ordinary preview at port 5173 remains disabled.
2. Open `.secrets/d31/access.txt` locally in VS Code. Keep this owner-only, Git-ignored file private. Enter the planner password and verify the assigned store.
3. Enter the exact SKU from the file. Check the six fields on each page. Use **Next** and **Previous** to compare the source record IDs and snapshot times. Each page represents one original observation. The order follows source type and original row position. Do not infer current availability.
4. Sign out. Check that results, store and query disappear. Close the temporary browser when finished.

**PM walkthrough.** The PM reported successful password sign-in, access to the assigned store and two historical disruption observations for the selected SKU. The PM then approved this bounded workflow. The two observations remain separate. Their presence alone establishes neither a shared cause nor current stock.

The engineering checks below cover field accuracy and session handling. The PM did not report separate manual checks of those controls. Other identifier types, investigation detail and broader user validation remain open.

## Local lifecycle

With local Docker Desktop, Python 3, OpenSSL and Chrome available, use `python3 scripts/d31.py start` only when stopped. The launcher checks the local Docker socket and builds dedicated images. The one-day test certificate and credentials are unique to the run. After review, use `python3 scripts/d31.py stop` to remove the dedicated Compose project, in-memory database, audit events and local run directory. Stop and start again to renew. Do not place other files in that directory.

Only the offline importer sees the eight read-only CSV mounts. It checks the source manifest and selects a store and SKU with the most repeated observations, preferring complete stock and snapshot fields. This deterministic test selection establishes no real entitlement. The web service receives separate planner, [source administrator](../engineering/ENG-07.md#local-dashboard-walkthrough) and audit database credentials. Its session checks every ten seconds do not reset the 15-minute idle limit. A hidden page clears results immediately. A visible page clears on the next failed session check.

## Engineering verification

The three specialist agents implemented provisioning, the API and the frontend. The lead integrated the launcher and verified the demonstration. Run `python3 scripts/check-d31.py` before user review only. It signs in repeatedly and invalidates the active session.

- All eight original checksums and row counts matched. Two observations matched their original Meridian rows field for field over HTTPS and in Chrome.
- Verified missing authentication, missing CSRF proof, attempted store override, invalid pages, a SKU exclusive to other stores, disabled detail and post-logout denial.
- Chrome verified paging in both directions, Back navigation, sign-out and automatic clearing after another login invalidated the displayed session. The browser logged local certificate and headless display diagnostics. This run used a key-specific test exception.
- Idle expiry is covered with a controlled clock and data-free browser tests. The connected UI test used session rotation. No production trust, retention, multi-user isolation or accessibility certification is claimed.
- Local `./scripts/ci.sh` passed on the implementation working tree. All 15 backend tests passed, including idle expiry during background checks. Strict typing, lint, frontend checks and isolated health, shell and denied-route smoke tests passed. This was a local run during implementation, not a remote CI result.

## ENG-06 historical review

Refresh the dedicated Chrome window and sign in again after automated checks. Search with the local demo SKU and choose **Investigate observation**. Read the three limits under the observation. Choose **Compare observations** and check that both cards share one explanation. Return to Search and confirm the explanation clears.

The labels describe what this historical demonstration can establish. No live risk rule runs. Receipt remains unknown without linked store receipt proof. No donor recommendation is available. These static explanations use no new response fields. The private [ENG-05 assessment](../engineering/ENG-05.md) stays outside the planner API.

The PM accepted this historical explanation panel on 2026-12-24 (D-35). Live evaluation and receipt verification remain unavailable.
