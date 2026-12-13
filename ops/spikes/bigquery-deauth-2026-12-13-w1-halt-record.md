# BigQuery connector de-auth, 2026-12-13: the W1 slot's halt record

**Status: HALT RECORD, CLOSED as a run. Nothing was written to BigQuery.** There is no `ops.run_log` row (not even `started`), no `ops.web_calls` row and no `ops.alerts` row. `Weekly_Catalyst_Calendar.md` was NOT overwritten. It still carries the prior cycle's content and ISO-week marker (`2026-W49`). Author: Claude (agent), W1 (Catalyst Calendar, Strategies A and C) slot of 2026-12-13, fired on schedule (cron `30 7 * * 0`).

**This is the incident's per-incident repo record.** W1 is the first slot to detect this outage (see §2). Later slots should append their accounts here, one `## <slot> slot, <date>: HALTED` section each, and keep the calendar event's description short.

**Read first:** `Claude_Task_Plan.md` §Observability → connector pre-flight → BigQuery unreachable branch, and the FLEET CONNECTOR-DOWN DISPOSITION TABLE (W1 row: HALT, `catchup_safe`); `ops/RUNBOOK.md` §26 / §48. Precedents: `bigquery-deauth-2026-11-22-w1-halt-record.md` (the same slot, same signature, three weeks earlier) and `bigquery-deauth-2026-10-20-ops1-halt-record.md`.

---

## 1. What happened

- **Clock at pre-flight:** UTC `2026-12-13 07:38`, **Denver `2026-12-13 00:38 MST` (Sunday)**. The operating-plane date is **2026-12-13**, ISO week **2026-W50**.
- **Signature:** the first BigQuery call returned `MCP server "Google-Cloud-BigQuery" needs you to sign in again (run /mcp to re-authenticate)`. That call was the pre-flight `state.trading_day_today` read, combined with the SAME-DAY DOUBLE-RUN GUARD read of `ops.run_log`. One reconnect (a ToolSearch reload naming the server, then the same read) returned the same error. As a diagnostic only, `bq query` with the session's ambient CLI credentials returned `Invalid Credentials`. That is not the connector's credential, and W1 would not write through it. This is the re-auth class, which is non-waitable (TRANSIENT-FAILURE WAIT-AND-RETRY, NON-WAITABLE: auth), so no retry ladder was run.
- **Consequence for the double-run guard:** it could not be evaluated, so whether a prior W1 fire completed today is UNKNOWN. None is expected, because OPS0/OPS2 catch-up fire later in the day.

## 2. Bracketing the onset

- **Last known-good:** not established from git. The most recent `origin/main` commits (2026-12-12, PRs #269–#271 and the Dependabot merges) are interactive or dependency changes that do not need BigQuery at commit time, so they bracket nothing.
- **First detection:** this slot, at **00:38 MST on 2026-12-13**.
- **No `[Claude] ATTENTION — RE-AUTH BigQuery connector` event existed** for 2026-12-06 to 12-20. A full-text list search for "RE-AUTH BigQuery" at 00:39 MST found none. This slot created it: event id `ipc6qa1m373t0q8shmhs2ktlno`, 00:50–01:20 MST on 2026-12-13, with popup and email reminders at 0 min.
- **Recurrence note (context, not a new finding):** this is the second W1-slot de-auth in three weeks, after 2026-11-22. Both were detected at the Sunday 00:3x MST W1 fire, the first BigQuery-touching slot of the Sunday cohort. That is expected for whichever slot fires first after a token lapses, and is not evidence that W1 causes it.

## 3. Disposition, and what this fire deliberately did NOT do

- **HALTED**, per the disposition table's W1 row. W1's inputs are all BigQuery: `state.open_queue`, `events.decision_log`, D1 `research-screen` records, `ops.run_log` for the CATALYST-GATE MODE STEP 1 gate date, `state.open_queue_detail` and `state.market_calendar`. So are its owed writes: `ops.web_calls` and run logging.
- **No web research was done.** No Parallel `web_search`/`web_fetch`, FMP, IBKR or HF call was made by the orchestrator or any sub-agent, and no sub-agents were spawned. **METERED SPEND: ZERO**, so no `ops.web_calls` row is owed for today. The FMP pull was deliberately not issued: every metered call owes an `ops.web_calls` row that cannot be written while BigQuery is down. Because no Parallel call was made, the SEARCH GUARD was never reached, and no `[Routine paused]` email was sent.
- **`Weekly_Catalyst_Calendar.md` was not rewritten.** Its first line is still the previous cycle's marker `2026-W49`, so W4's upstream-freshness gate will correctly see W1 as not fresh for 2026-W50 instead of reading a half-built calendar.
- **No `ops.run_log` backfill is owed or licensed after re-auth.** W1 is `catchup_safe: true`, so the catch-up path replays the missed slot once BigQuery is back: OPS2's inline executor, fed by `state.catchup_refire_readiness`, with OPS0 STEP 2 as fallback. W1's own SAME-DAY DOUBLE-RUN GUARD makes that replay a clean single run.
- **Never read this as a quiet week:** this fire makes no claim about this week's catalysts, the A-queue census or the gate date. All three are UNKNOWN.

## 4. Operator action

Re-authorize the Google-Cloud-BigQuery connector in claude.ai connector settings, then resolve per RUNBOOK §26. Until then, BigQuery-dependent slots halt or degrade under their own limbs: today W2, W3, W4, W5 and OPS2/OPS0 halt, and D1 degrades.

## 5. Recovery procedure

- **Replay order:** W1 first (its own catch-up via `catchup_safe`), then its declared dependent **W4** (`ops/cadence.yaml` `depends_on: [W1, W2, W3]`). W4 runs its own catch-up loop and recovers once the upstream's catch-up lands; it also waits on W2 and W3, which halt on the same outage.
- **Expected signature after re-auth:** there is no W1 `run_log` row for 2026-12-13 until the catch-up replays it, and `Weekly_Catalyst_Calendar.md` stays at `2026-W49` until then. Cadence and period-watch dead-man switches may record the gap, and W4's dependency gate may hold. That is expected, not a fresh fault.

## W2 slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-13 08:02`, Denver `01:02 MST` (Sunday), ISO week **2026-W50**. W2 (Post-Event Enrichment, Strategy B), fired on schedule (cron `0 8 * * 0`).
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so the SAME-DAY DOUBLE-RUN GUARD read of `ops.run_log` could not be issued. As a diagnostic only, `bq ls` with the session's ambient CLI credentials returned `Invalid Credentials`. Auth class, non-waitable, so no retry ladder.
- **Disposition: HALTED**, per the disposition table's `catchup_safe` HALT row. Every W2 input is BigQuery: D1 `research-screen` and candidate rows since W2's last completion (the watermark itself is in `ops.run_log`), `events.queue_events` dedup, `state.current_regime` for the ROUTER GATE, and `state.current_positions`. Its owed writes are too: the `post-event-enrichment` decision row, `ops.web_calls` and run logging.
- **Not done:** no sub-agents spawned, and no Parallel, FMP, IBKR or HF call was made, so **METERED SPEND: ZERO**, no `ops.web_calls` row is owed, and the SEARCH GUARD was never reached (no `[Routine paused]` email). `Weekly_Post_Event_Screen.md` was NOT rewritten. Its first line is still `2026-W49`, so W4's freshness gate sees W2 as not fresh for 2026-W50.
- **Calendar:** one line, `UPDATE 01:03 MST W2 halted`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. The description was well under the cap.
- **Never read this as a quiet week:** B's intake, router state and trajectory series are UNKNOWN for 2026-W50. The catch-up path replays W2 after re-auth, and W2's own double-run guard keeps that replay to a single run.

## W3 slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-13 09:04`, Denver `02:04 MST` (Sunday), ISO week **2026-W50**. W3 (Open-Position Deep-Dive, Strategies A, B, C, E), fired on schedule.
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so the SAME-DAY DOUBLE-RUN GUARD read of `ops.run_log` could not be issued. As a diagnostic only, `bq query` with the session's ambient CLI returned `Cannot start a job without a project id` (no usable ambient credential either). Auth class, non-waitable, so no retry ladder.
- **Disposition: HALTED**, per the disposition table's `catchup_safe` HALT row. W3's inputs are BigQuery: `state.current_positions` (the position set), `events.decision_log` entry records and D1 development/action records since W3's last completion (the watermark is in `ops.run_log`), `state.signal_marks_curated`, `events.regime_events`, and `state.shock_price_leg_status`. So are its owed writes: `ops.web_calls`, run logging, and any `immediate_action_flagged` alert.
- **Not done:** no sub-agents spawned, and no Parallel, FMP, IBKR or HF call was made, so **METERED SPEND: ZERO**, no `ops.web_calls` row is owed, and the SEARCH GUARD was never reached (no `[Routine paused]` email). `Weekly_Position_Deep_Dive.md` was NOT rewritten. Its first line is still `2026-W49`, so W4's freshness gate sees W3 as not fresh for 2026-W50.
- **Calendar:** one line, `UPDATE 02:05 MST W3 halted`, added to event `ipc6qa1m373t0q8shmhs2ktlno`.
- **Never read this as a quiet week:** thesis status for every open A/B/C/E position (including W49's further-research name MCY) is UNKNOWN for 2026-W50. The catch-up path replays W3 after re-auth, and W3's own double-run guard keeps that replay to a single run.

## M1R slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-13 13:06`, Denver `06:06 MST` (Sunday). M1R (Out-of-cycle Regime Re-score), fired on schedule (cron `0 13 * * 0,1,2,3,4`).
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so the pre-flight `state.trading_day_today` read could not be issued. As a diagnostic only, `bq query` with the session's ambient CLI returned `Cannot start a job without a project id`, then `Invalid Credentials` with an explicit project (`gcloud auth list`: no credentialed accounts). Auth class, non-waitable, so no retry ladder.
- **Disposition: HALTED**, per the disposition table's M1R row (queue-driven AND `catchup_safe`). The fast path was not entered: STEP 1's gate (`state.open_queue_detail`, queue `PENDING_REGIME_REFRESH`) could not be read, so whether a regime-refresh item is open is **UNKNOWN**. This is NOT the quiet-day "No open regime-refresh item" outcome.
- **Not done:** no `ops.run_log` row (not even `started`), no `CALL ops.sp_auto_resolve_alerts()`, no `events.regime_events` or `events.queue_events` write, no STEP 4 alert resolve. No sub-agents spawned, and no Parallel, FMP, IBKR or HF call was made, so **METERED SPEND: ZERO**, no `ops.web_calls` row is owed, and the SEARCH GUARD was never reached (no `[Routine paused]` email).
- **Calendar:** one line, `UPDATE 06:07 MST M1R halted`, added to event `ipc6qa1m373t0q8shmhs2ktlno` (description well under the cap).
- **Recovery:** the catch-up path replays M1R after re-auth; its gate predicate is `due_date <= today`, so any item due today is still found, and a drained item makes a second fire a no-op. `ops/cadence.yaml` declares no `depends_on` consumer of M1R, so no dependent replay is owed. No `ops.run_log` backfill.

## D1 slot, 2026-12-13: DEGRADED (not halted)

- **Clock at pre-flight:** UTC `2026-12-13 22:02`, Denver `15:02 MST` (Sunday). D1 (Market Development Scan) fired on schedule.
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable.
- **Disposition: DEGRADED MODE**, per the disposition table's D1 row. The research ran in full on IBKR, Parallel, FMP, HF and the key-less Nasdaq and EDGAR endpoints, and `Daily.md` was written with the degraded banner. Every BigQuery side-write is carried as generated, digest-checked SQL in D1's own record, `ops/spikes/bigquery-deauth-2026-12-13-d1-deferred-writes.md`. Land it per its §2.
- **Calendar:** one line, `UPDATE 15:03 MST D1 degraded (...)`, added to event `ipc6qa1m373t0q8shmhs2ktlno`.
- **Owed by downstream slots tonight:** D2a, D2 and D3 HALT per their limbs. D2 must not act on `d1_actions` until re-auth. That covers two B exits (IRTC convergence, NRIX carried) and three B thesis handoffs (GME, FIZZ, CORT). No `ops.run_log` backfill.
- **Unfiled findings:** see D1's record, §6.

## Unfiled findings

- None new. `ops.alerts` is unreachable, so nothing was filed.
