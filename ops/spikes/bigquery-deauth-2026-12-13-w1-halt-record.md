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

## D2a slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-13 22:40`, Denver `15:40 MST` (Sunday, a non-trading day; last completed session Fri 2026-12-11). D2a (Broker Reconcile & Snapshot) fired on schedule (cron `40 22 * * 0,1,2,3,4`).
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `bq query` returned `Invalid Credentials` and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable. The SAME-DAY DOUBLE-RUN GUARD could not be read.
- **Disposition: HALTED**, per D2a's own CONNECTOR-DOWN DISPOSITION (Step 0 does not run "unconditionally" into a dead sink). Not done: no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no `events.trade_fills` / `position_events` / `parking_events` / `queue_events` / `cash_flows` write, no marks or signal ingest, no TECHNICAL_SIGNAL rows, no engine recompute, no `ops.account_snapshot` row, no alert. No order or instruction was created or deleted. The D2 chain-call was not attempted.
- **Perishable evidence captured:** `ops/spikes/bigquery-deauth-2026-12-13-d2a-ibkr-capture.md` (read-only, ~22:41Z). It holds the account summary, balances, positions, orders, instructions, 30-day trades, PA performance (YTD/1Y arrays elided to scalars), and SPY daily bars as the session-confirming bar.
- **Measured cost of the halt (tonight):**
  - *Staged-order re-craft:* `get_account_orders` = `[]` and `get_order_instructions` = `[]`, so nothing live was stranded. The events-side registry (`state.open_orders`) could not be read, so a pending registry row with no live instruction is possible. It would have been re-crafted for Monday's session anyway (DAY TIF; Sunday has no session), so the next D2a run loses nothing.
  - *§13.E sweep/cover:* settled cash is **-$401.94**. The 2026-12-08 SELLs (SYY, RELY) were settled well before then, so no unsettled paired-SELL proceeds are visible to raise the bridge. The raw figure is past the -$5 cover threshold, so a VOO cover (about 0.6 sh at ~$651) looks owed. **But tonight it would have been deferred regardless:** Sunday has no session (SUNDAY / NO-SESSION rule). The cover is owed at the next run that can read the bridge-adjusted figure from BigQuery. It is a margin debit carried over the weekend, not new exposure.
  - *Connector-sanity band:* the prior baseline (`state.account_latest.nav`) is unreadable. The PA 1D period gives start_nav 10669.59 (2026-12-11) → 10703.78, +0.32%, far inside ±15%.
- **Recoverable vs not:**
  - *Recoverable from source (must NOT be frozen from this record):* the 2026-12-11 `daily_marks`/`signal_marks` (immutable IBKR/FMP daily bars), the TECHNICAL_SIGNAL rows for 2026-12-11, and fill reconciliation. Every 30-day fill is listed in the capture, and broker fills are idempotent on `trade_id`. The latest fill is 2026-12-09 14:30Z, a session D2a's own 12-09/12-10 runs covered. The SPY bars in the capture are session confirmation only.
  - *Not recoverable after today:* the carried `ops.account_snapshot` row for `snapshot_date` 2026-12-11 (Friday has no D2a slot, so tonight was its only writer). NAV/cash/buying power carry over the weekend cleanly. The TWR columns would be query-instant values in any case. If the operator wants the row, it is `nav 10703.78, total_cash -401.94, buying_power 31108.43, available_funds 7777.11, gross_position_value 11104.31, sgov_market_value 6964.19 (VOO 10.6944 sh; no SGOV held), twr_1d 0.00320417, twr_7d -0.02457683, twr_mtd -0.01672296, twr_ytd -0.08684119, twr_1y -0.08684119, source 'D2a-connector-carried'`. It must be marked as written from this record, never by a replayed D2a backfilled `completed`.
- **Not to be backfilled `completed`:** per RUNBOOK §48, D2a's catch-up watermark must not advance past an unlanded mark-day. The next genuine D2a run (Mon 2026-12-14 16:40 MST, or a re-auth catch-up) will count 2026-12-11 as a missed trading day via the D2A MISSED-TRADING-DAY COUNT and backfill its marks itself.
- **Calendar:** one line, `UPDATE 15:41 MST D2a halted. ESCALATION: first order-staging routine blocked ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. This is the sanctioned material addition: the first order-staging routine blocked today.
- **Metered spend:** IBKR reads only. No Parallel, FMP or HF call was made, so no `ops.web_calls` row is owed and the SEARCH GUARD was never reached.

## D2 slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-13 23:15`, Denver `16:15 MST` (Sunday, a non-trading day; next session Mon 2026-12-14). D2 (Daily Action Conversion) fired on its own cron. D2a's chain-call did not fire because D2a halted.
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `bq query` without a project returned `Cannot start a job without a project id`, and with `--project_id` it returned `Invalid Credentials`. Auth class, non-waitable. The SAME-DAY IDEMPOTENCY GUARD and the CATCH-UP CHECK's `state.routine_catchup_window` read could not be issued.
- **Disposition: HALTED**, per D2's CONNECTOR-DOWN DISPOSITION. Two reasons apply, and they are separate findings:
  - (a) the connector cannot be read;
  - (b) the FATAL DEPENDENCY GATE would also RAISE against a live connector, because D2a halted with no `ops.run_log` row and D1 degraded with its terminal row deferred.
- **Not done:**
  - No `ops.run_log` row (not even `started`).
  - No `sp_auto_resolve_alerts` call.
  - No ROUTER EVERY-RUN DUTIES (measured triggers, scored axes, daily divergence clause).
  - No STEP 1 drain.
  - No `events.*` write and no alert.
  - No order or instruction was created or deleted.
  - **`Watchlist.md` was NOT edited.** The B four-part identity dedupe for GME/FIZZ/CORT is a BigQuery read, and D1 deferred it to D2. The CLOSED-WINDOW COHORT annotation was also not run. Its unannotated-window census needs no BigQuery, but it belongs to the same Watchlist pass and is left for the replay.
- **Connector-free checks run (per the limb):**
  - *Prose vs `d1_actions` cross-check, today's `Daily.md` (commit `b1d78e83`): MATCH, 5 vs 5.*
    - Exits: 2 vs 2. B:IRTC, convergence target $111 hit (12-11 close 113.18). B:NRIX, invalidation_1 met (Sanofi STAT6 termination, carried since 12-09).
    - New B thesis handoffs: 3 vs 3. GME (event 2026-12-10), FIZZ (2026-12-10), CORT (2026-12-11).
    - Add, watchlist, router and park: 0 vs 0.
    - The block parses as YAML. The file carries D1's degraded banner, and its thesis entries' `source_research_screen_id` reads "DEFERRED (BigQuery down)". The replay must take that id from D1's deferred-writes landing, not from this record.
  - *HISTORY-DEPTH PRECHECK (git half):* the clone is not shallow. `origin/main` has 2170 commits back to 2026-05-08, so the window is fully visible.
    - D2's last completion could not be read. Git's last D2 landing is `7f1a6b3b` (2026-12-10 23:26Z, D2 2026-12-10).
    - `Daily.md` commits since then: only `b1d78e83` (today).
    - So the backfill set on replay is today's snapshot alone, unless D2's `ops.run_log` watermark proves older than 12-10.
- **Measured cost of the halt:**
  - *Broker state at 23:16Z:* `get_account_orders(show_completed=true)` = `[]` and `get_order_instructions` = `[]`. No re-craft was due, and nothing live was stranded. The events-side registry (`state.open_orders`) could not be read, so a pending registry row with no live instruction is possible. D2a owns that reconciliation.
  - *Two B exits (IRTC, NRIX) were NOT staged for Monday 2026-12-14's session.* This is the real cost of tonight's halt. Each exit's first possible session slips from Mon 12-14 to the session after the first D2 run with BigQuery back (Tue 12-15 if re-auth lands before Monday evening's D2). Both are mechanical criteria (convergence target, thesis invalidation), so the delay is market exposure on two positions, not lost analysis.
  - *Three B thesis handoffs:* the entry windows (10 trading days from the event) close no earlier than ~2026-12-24. A one- or two-day slip does not perishably cost them. Also, the B router read DO-NOT-ACTIVATE as of D2 2026-12-10 (`7f1a6b3b`). That is unverified tonight, but if it still holds, the replay router-declines them.
  - *Park conversion (item 6):* retired 2026-10-15, so there is no park cost. The -$401.94 settled-cash cover belongs to D2a §13.E (see D2a's section above), not to D2.
- **Recoverable vs not:**
  - *Recoverable, replay re-derives it:* all five `d1_actions` bullets. `b1d78e83:Daily.md` is durable in git, and D2's CATCH-UP CHECK unions it via `git show` even after Monday's D1 overwrites `Daily.md`, because D2's watermark cannot have advanced past 12-10. Re-verify every exit criterion and handoff move on live data at replay; do not act from the figures quoted here. No share counts or reference prices are frozen into this record on purpose.
  - *UNKNOWN, never empty:* `state.open_queue` (the STEP 1 drain set), the measured-trigger set, unanswered `FUNDAMENTAL_AXIS` dates and the daily divergence outcomes.
  - *Not recoverable:* the Monday-session timing of the two exits. Nothing else.
- **Owed by the replay (D2, on re-auth, after D2a's catch-up lands):** the ARQT and MTRN convergence-target verification against their 12-11 closes. D1's deferred-writes §6 assigns it to D2, and it can add exits. Then the GME/FIZZ/CORT four-part dedupe and the normal run.
- **Not to be backfilled `completed`** (RUNBOOK §48). The slot stays missed, and the catch-up replay produces D2's genuine row.
- **Calendar:** one line, `UPDATE 16:20 MST D2 halted ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`.
- **Metered spend:** IBKR reads only (two). No Parallel, FMP or HF call was made, so no `ops.web_calls` row is owed and the SEARCH GUARD was never reached.

## Adversarial Review Attacker slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-14 00:05`, **Denver `2026-12-13 17:05 MST` (Sunday)**. The operating-plane date is **2026-12-13**, not the UTC 12-14. The adversarial-review attacker fired on schedule (cron `0 0 * * 1,2,3,4,5`, the Denver-evening slot).
- **Signature:** the same one. The trigger's QUEUE GATE (`CALL ops.sp_queue_gate('AR_att', ...)`) could not be issued: reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `bq ls --project_id=stock-trading-498512` returned `Invalid Credentials`, and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable, so no retry ladder. A gate that errors writes nothing and hands off to the full section, and that section's CONNECTOR-DOWN DISPOSITION then requires a HALT.
- **Disposition: HALTED**, per the attacker section's own CONNECTOR-DOWN DISPOSITION. This routine's only input (`state.open_queue_detail`, queue `PENDING_REVIEW`) and every output it has (`ops.sp_write_adversarial_review`, the `attacker-complete` transition, `sp_raise_alert_once`, `ops.run_log`) are BigQuery.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no STEP 0 reconciliation, no due scan, no RESIDUAL SWEEP and no heal check. No transcript or queue write, no alert, and no sub-agents spawned. No Parallel, FMP, IBKR or HF call was made, so **METERED SPEND: ZERO** and the SEARCH GUARD was never reached (no `[Routine paused]` email). **The quiet-day line was NOT emitted:** the review lane's state is **UNKNOWN, not empty**.
- **Measured account:** the lane's last enqueue date and the current gap are **UNKNOWN**, because both come from `events.queue_events`, and there is no repo mirror of that queue (the retired `Pending_Adversarial_Reviews.md` is not one). Prior only, not a finding: the lane's only recurring producer is the month-start `divergence-review` batch from M1b, so a 2026-12 batch is plausibly open or already drained. Nothing in this fire can tell which.
- **HISTORY-DEPTH PRECHECK (git half):** `git rev-parse --is-shallow-repository` = `false`, so the clone is complete. `origin/main` head is `2a958f67` (2026-12-13 23:20Z).
- **Recoverable vs not:**
  - *Recoverable exactly:* STEP 0, the due scan and the RESIDUAL SWEEP all replay against the same committed artifacts. An entry due today is still due on the replay.
  - *Not recoverable:* the due-date timing for anything whose `attacker_due_date` is 2026-12-13 or earlier. Its paired `orchestrator_due_date` slips with it.
- **Cascade to the orchestrator slot:** the orchestrator's due predicate needs `status = 'attacker-complete'`, which only the attacker writes. Even if re-auth lands first, an orchestrator fire before the attacker's replay will correctly find nothing, and **must not read that as a quiet lane**. Replay the pair in order: attacker first, then orchestrator.
- **Not to be backfilled `completed`** (RUNBOOK §48). The next genuine attacker fire, Mon 2026-12-14 18:00 MST, or a catch-up replay, does the scan.
- **Calendar:** one line added to event `ipc6qa1m373t0q8shmhs2ktlno` (the description had ample headroom). The sanctioned material addition: this is the first review-lane routine blocked; every earlier report was on the research or capital path.

## Adversarial Review Orchestrator slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-14 00:35`, **Denver `2026-12-13 17:35 MST` (Sunday)**. The operating-plane date is **2026-12-13**. The orchestrator fired on its regular schedule, 35 minutes after the attacker.
- **Signature:** the same one. The trigger's QUEUE GATE (`CALL ops.sp_queue_gate('AR_orc', ...)`) could not be issued: the Google-Cloud-BigQuery connector refused a reconnect with its existing sign-in. Diagnostic only: `bq query 'SELECT 1'` returned `Invalid Credentials`. This is the auth class, which is non-waitable, so no retry ladder ran. A gate that errors writes nothing and hands off to the full section.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE's AR_orc row (HALT, through the UPSTREAM-HALT LIMB, with AR_att's limb cascading to it). Every input (`state.open_queue_detail` `attacker-complete` rows, `state.adversarial_reviews_current`, the AR_att transcripts) and every output (`ops.sp_write_adversarial_review`, the queue drain, `ops.sp_score_theater`, `sp_raise_alert_once`, `ops.run_log`) is BigQuery.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no due scan, no grading, no echo check and no artifact-drift resolve. No sub-agents were spawned. No Parallel, FMP, IBKR or HF call was made, so **METERED SPEND: ZERO**. The SEARCH GUARD was never reached, so no `[Routine paused]` email was sent. **The quiet-day line was NOT emitted:** the `attacker-complete` backlog is **UNKNOWN, not empty**.
- **Upstream note:** the paired attacker slot also halted (section above), so nothing new could have reached `attacker-complete` today. Any backlog from before today is unreadable.
- **HISTORY-DEPTH PRECHECK (git half):** `git rev-parse --is-shallow-repository` = `false`. `origin/main` head is `678a8834` (2026-12-14 00:10Z).
- **Recoverable vs not:** everything is recoverable exactly. The orchestrator's due predicate is `<= today`, so any entry due on 2026-12-13 is still due at the next fire. Only the timing slips. Queue-driven and not `catchup_safe`: no replay is owed. The next regular fire (Mon 2026-12-14 18:35 MST) picks it up, **after** the attacker's 18:00 MST fire.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line added to event `ipc6qa1m373t0q8shmhs2ktlno`. It is not a material escalation: the AR_att line already forecast this slot.

## D3 slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-14 00:46`, **Denver `2026-12-13 17:46 MST` (Sunday)**. The operating-plane date is **2026-12-13**, not the UTC 12-14. D3 (Calendar Hygiene) fired on schedule (cron `45 0 * * 1,2,3,4,5`, the Denver-evening slot).
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so the SAME-DAY DOUBLE-RUN GUARD read of `ops.run_log` and the `state.trading_day_today` anchor could not be issued. Diagnostic only: `bq query` returned `Cannot start a job without a project id`, and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable, so no retry ladder.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE's D3 row (HALT, `catchup_safe`). The FATAL dependency gate (`sp_assert_deps('D3', ['D2'])`) would also RAISE against a live connector, since D2 halted above with no `ops.run_log` row.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, and no `state.trading_enabled` read. No queue hygiene, no venue-claim, cash-flow-source or lifecycle-provenance checks, no monitor-promotion or model-of-record read, no CI-findings adjudication or live-SQL self-heal, no unwired-monitor bridge, no GO-WITHOUT-ORDER check, no OPS0 watchdog fallback and no trigger self-registration. No display-timezone write either (see below). No order or instruction was created or deleted, and no alert or `events.*` write was made. No sub-agents were spawned, and no Parallel, FMP or HF call was made, so **METERED SPEND: ZERO**, no `ops.web_calls` row is owed, and the SEARCH GUARD was never reached (no `[Routine paused]` email). **The quiet-day line was NOT emitted:** `state.open_queue`, `state.open_orders` and every monitor view are **UNKNOWN, not clean**.
- **Connector-free reads (read-only, recorded so the replay need not re-derive them):**
  - *IBKR at ~00:47Z:* `get_account_orders(show_completed=true)` = `[]` and `get_order_instructions` = `[]`. That matches D2a and D2 above. Nothing is live to garbage-collect, re-craft or pre-fill re-check. A pending `state.open_orders` row with no live instruction is still possible, because the registry is unreadable. Sunday has no session, so no order could have filled or expired since D2's read.
  - *Calendar walk (next 90 days, `[Claude]` full text):* the only `[Claude]` event is this incident's own `ATTENTION — RE-AUTH BigQuery connector` event (`ipc6qa1m373t0q8shmhs2ktlno`). It correctly stays until a pre-flight passes. No legacy analysis event and no `Confirm order` event exist, so nothing is stale to migrate or delete. (The operator's own quarterly "Re-auth Stock-Trading BigQuery connector" reminder, 2027-01-01, has no `[Claude]` prefix and is not D3's to touch.)
  - *Display timezone:* the primary calendar's `timeZone` reads `America/Toronto`. Whether that differs from `state.user_tz` cannot be checked, so nothing was written. The replay's DISPLAY-TIMEZONE DETECTION handles it.
  - *HISTORY-DEPTH PRECHECK (git half):* `git rev-parse --is-shallow-repository` = `false`. `origin/main` head is `3273273a`. The golden-scenario change-set needs D3's last `completed` timestamp from `ops.run_log`, so it was not computed. Its only write, `INSERT INTO events.queue_events`, is BigQuery in any case.
- **Recoverable vs not:** everything is recoverable. Every D3 check reads current BigQuery state or a window anchored to D3's own last completion (`state.go_without_order` per `bigquery/105`), so the replay sees whatever tonight would have seen. Only the timing slips. Nothing perishable was observed outside BigQuery beyond the empty broker reads above.
- **Recovery:** D3 is `catchup_safe`, so the catch-up path replays it after re-auth. It must land **after** D2's replay, because D3's dependency gate requires D2 `completed` for the day. `ops/cadence.yaml` declares no `depends_on` consumer of D3, so no dependent replay is owed. The next regular fire is Mon 2026-12-14 18:45 MST.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 17:48 MST D3 halted ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. The description was well under the cap. It is not a material escalation.

## OPS0 slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-14 04:31`, **Denver `2026-12-13 21:31 MST` (Sunday)**. The operating-plane date is **2026-12-13**. OPS0 (Cadence Watchdog) fired on schedule. The Google-Cloud-BigQuery connector was retried once and refused (it needs a fresh sign-in). There are no `gcloud`/`bq` credentials in the container either.
- **Disposition:** HALT, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE (OPS0 row). No `ops.run_log` row, no `ops.alerts` row, no `events.decision_log` row, no `ops.catchup_refire_log` row.
- **Steps not performed, state UNKNOWN (not "nothing pending"):** STEP 1/2 (`state.catchup_refire_readiness`), STEP 2b (never-refire manual-rerun notices for D2a/D2, which are both owed per their sections above), STEP 2c (`state.staged_order_reconciliation_overdue`), STEP 5 (web-call coverage, FMP budget), and the unfiled-findings intake (it runs on OPS0's first run after re-auth).
- **STEP 3 (Sunday trigger-config sweep) did not run for 2026-W50.** It needs `ops.sp_record_trigger_observation` / `ops.trigger_change_intents` writes and a `trigger-audit` decision-log row, all BigQuery. Separately, no `RemoteTrigger` tool is in this session, so even with BigQuery up this sweep would have gone to its FALLBACK-2 `trigger_audit_needs_chrome` alert. The next Sunday sweep is 2026-12-20. `instruction`/`enabled` drift keep their nightly headless coverage (`state.instruction_drift`) once BigQuery is back.
- **STEP 4 (git landing sweep), git half only — no connector needed:** `git rev-parse --is-shallow-repository` = `false` (DEEPENED-OK; the clone is complete). After `git fetch --prune`, `origin/main` = `0d944017`, and **every `origin/claude/*` ref is an ancestor of `origin/main`. Zero stranded candidates.** (c)/(e) would have raised and resolved nothing on that evidence. (f) needs `ops.run_log` and was not run.
- **Recoverable vs not:** everything is recoverable. Each OPS0 read is a current-state view, and STEP 2b's notices are re-derived nightly from `state.cadence_watch`, so the first post-re-auth OPS0 run sees what tonight would have seen. OPS0 is not `catchup_safe`, so no replay is owed. The next regular fire is Mon 2026-12-14 21:30 MST. `ops/cadence.yaml` declares no `depends_on` consumer of OPS0, so no dependent replay is owed.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 21:31 MST OPS0 halted ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. It is not a material escalation.

## W5 slot, 2026-12-13: HALTED

- **Clock at pre-flight:** UTC `2026-12-14 05:06`, **Denver `2026-12-13 22:06 MST` (Sunday)**. The operating-plane date is **2026-12-13**. W5 (Factbase & Analytics Consolidation) fired on schedule.
- **Signature:** the same one. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so the SAME-DAY DOUBLE-RUN GUARD read of `ops.run_log` and the `state.trading_day_today` anchor could not be issued. Diagnostic only: `bq query` returned `Cannot start a job without a project id`, then `Invalid Credentials` with an explicit project, and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable, so no retry ladder.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE's W5 row (HALT, `catchup_safe`). Halting is over-determined: the FATAL dependency gate (`sp_assert_deps('W5', ['W4'])`) would also RAISE against a live connector, because W4 has no completion this week (W1/W2/W3 halted above, and this record has no W4 section).
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`. No factbase mirroring: `Watchlist.md`, `Operating_Protocols.md`, `B_Sub_Pattern_Taxonomy.md` and `strategy/roster.yaml` were NOT edited, because every mirror is driven by an `events.decision_log` read since the last W5 watermark. No analytics review (calibration, wash-sale, process scorecard, capital-utilisation heals, period-missed heal, external-spend digest), no SPEC-DEFECT NOTICE INTAKE, no review-lane enqueue-gap check, none of the five active_auto loops (no heartbeat INSERTs, no auto-revert checks), no arsenal digest, theater/referee scoring, research-quality or capital-allocation/research-screen scorecards, no market-calendar auto-extend, no NO-GO shadow open/close, no vocabulary-drift watch, and no W5 outcome entry. No sub-agents were spawned and no Parallel, FMP, IBKR or HF call was made. **METERED SPEND: ZERO. No Parallel, web_search, web_fetch, FMP or HF call by the orchestrator or ANY sub-agent — an honest zero, not an omission.** No `ops.web_calls` row is owed, and the SEARCH GUARD was never reached (no `[Routine paused]` email). **Never read this as a quiet week:** the SPEC-DEFECT intake backlog, every heal condition and every loop readiness are **UNKNOWN, not clean**.
- **Recoverable vs not:** everything is recoverable exactly. W5's mirroring is watermarked on the last `completed` W5 run, so the replay re-scans every `events.decision_log` entry this slot would have read (the same self-heal the plan describes for a stranded W5). The analytics reads are current-state views. NO-GO shadow close-outs are keyed on `horizon_days` elapsed, so a late close-out marks a slightly later price but loses no row. The SPEC-DEFECT two-cycle escalation clock counts *completed* W5 runs, so this halt does not advance it.
- **Recovery:** W5 is `catchup_safe`, so the catch-up path replays it after re-auth. It must land **after** W4's replay, which itself waits on W1, W2 and W3. The next regular fire is Sun 2026-12-20.
- **HISTORY-DEPTH (git half):** `git rev-parse --is-shallow-repository` = `false`. `origin/main` head is `b76eeb2a`.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 22:08 MST W5 halted ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. The description was well under the cap. It is not a material escalation.

## Unfiled findings — FILED 2026-12-15

- None new.
- **OPS0 slot (owner: OPS0 / Q4 step E):** the weekly trigger-config sweep for 2026-W50 was not performed (see OPS0's section). File it as an `ops.alerts` info row on intake so the coverage gap stays on record until the 2026-12-20 sweep. `ops.alerts` is unreachable, so nothing was filed.
- **D2a slot (for the next D2a run, which owns it):** the broker shows settled cash of -$401.94 on 2026-12-13 with no live orders. If the bridge-adjusted figure confirms it at or below -$5, the §13.E park cover is owed at the first session with BigQuery back. It is in scope for that run's ordinary Step 0, so no separate queue row is needed.
- **D3 slot:** none new.
- **D2 slot:** none new. The ARQT/MTRN convergence check and the two unstaged B exits are owned by D2's own replay (see D2's section), so no queue row is needed.
- **W5 slot (owner: OPS0 intake):** the calendar event logs `SL2 halted` (18:07 MST) and this file has no SL2 section, and no W4 line appears on either surface. Either those slots did not land their repo records or W4 did not fire. Check `ops.run_log` and the trigger history for SL2 and W4 on 2026-12-13 at intake. Nothing was filed, because `ops.alerts` is unreachable.

## D1 slot, 2026-12-14: DEGRADED (not halted), second day of the incident

- **Clock at pre-flight:** UTC `2026-12-14 22:01`, Denver `15:01 MST` (Monday). D1 fired on schedule.
- **Signature:** unchanged. The Google-Cloud-BigQuery MCP reconnect with its existing sign-in was refused. `bq query` (diagnostic only) returned `Invalid Credentials` with an explicit project id. Auth class, non-waitable, so the ladder was not entered.
- **Disposition: DEGRADED MODE**, the same as 12-13. The research ran in full on IBKR, Parallel, FMP, HF and the key-less Nasdaq and EDGAR endpoints. Every BigQuery side-write is in `ops/spikes/bigquery-deauth-2026-12-14-d1-deferred-writes.md`. Land 12-13's record first, then 12-14's.
- **Calendar:** one line was added to event `ipc6qa1m373t0q8shmhs2ktlno`. Its clock label reads 15:08 MST, but the line was written at about 15:02.
- **Owed by downstream slots:** D2a, D2 and D3 HALT again while BigQuery is down.
  - 12-14's `d1_actions` carries everything still unconsumed: IRTC and NRIX exits, the GME, FIZZ and CORT handoffs carried from 12-13, and two new B handoffs, BMY and ORKA (anchor 2026-12-14).
  - D2's replay must run the four-part identity dedupe on all five handoffs before enqueueing.
  - Broker settled cash is −$401.88 with no live orders, so the park cover is still owed.
- **Unfiled findings:** see D1's 12-14 record, §6.

## D2a slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-14 22:40`, Denver `15:40 MST` (Monday, a trading day; the session closed at 16:00 ET, so this is a post-close read of today's session). D2a fired on schedule (cron `40 22 * * 0,1,2,3,4`).
- **Signature:** unchanged. Reconnecting the Google-Cloud-BigQuery MCP connector with its existing sign-in was refused. Diagnostic only: `bq query` returned `Invalid Credentials` and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable, so the retry ladder was not entered. The SAME-DAY DOUBLE-RUN GUARD could not be read.
- **Disposition: HALTED**, per D2a's own CONNECTOR-DOWN DISPOSITION. Not done: no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no `events.trade_fills` / `position_events` / `parking_events` / `queue_events` / `cash_flows` / `cash_flow_candidates` write, no marks or signal ingest, no TECHNICAL_SIGNAL rows, no engine recompute, no `ops.account_snapshot` row, no alert. No order or instruction was created or deleted. The D2 chain-call was not attempted.
- **Perishable evidence captured:** `ops/spikes/bigquery-deauth-2026-12-14-d2a-ibkr-capture.md` (read-only, ~22:41:50Z). It holds the account summary, balances, positions (24, all STK, no SGOV), orders, instructions, 7-day trades, PA performance (YTD/1Y arrays elided to scalars), and SPY daily bars as the session-confirming bar (a 2026-12-14 bar is present, close 697.43).
- **Measured cost of the halt (tonight):**
  - *Staged-order re-craft:* `get_account_orders` = `[]` and `get_order_instructions` = `[]`, so nothing live was stranded. The events-side registry (`state.open_orders`) could not be read. D2 halted on 12-13 and did not stage the IRTC/NRIX exits (see D2's 12-13 section), so no registry row from that run is expected.
  - *Fill reconciliation:* no broker fill since 2026-12-09 14:30Z (DAYS_7 window), so there is nothing new to mirror. The 12-08/12-09 fills were inside D2a's own completed 12-09/12-10 runs.
  - *§13.E sweep/cover:* settled cash is **-$401.88**. No unsettled paired-SELL proceeds exist: the latest SELLs (2026-12-08) had settled by 12-09. So the bridge-adjusted figure is about -$401.88, past the -$5 threshold. A VOO cover is owed: `ceil_to_4dp((401.88 + comm_buffer)/bid)`, about 0.626 sh at ~$642.80. **It was not crafted for Tue 12-15.** This is the first session the halt actually cost: on 12-13 Sunday would have deferred it anyway. The cost is one more session of a ~$402 margin debit (interest only, no new exposure). It is owed at the first D2a run with BigQuery back.
  - *Connector-sanity band:* the prior baseline (`state.account_latest.nav`) is unreadable. Against the 12-13 capture, NLV went 10703.78 → 10579.53 (-1.16%). The PA 1D series is 10669.59 (12-11) → 10573.95 (cps -0.896%). Both are far inside ±15%. SPY fell 705.29 → 697.43 (-1.1%) on the session, which explains the move.
- **Recoverable vs not:**
  - *Recoverable from source (must NOT be frozen from this record):* the 2026-12-11 and 2026-12-14 `daily_marks`/`signal_marks` (immutable IBKR/FMP daily bars), the TECHNICAL_SIGNAL rows for both dates, and fill reconciliation (idempotent on `trade_id`, no new fills anyway).
  - *Not recoverable after today:* the same-day `ops.account_snapshot` row for `snapshot_date` 2026-12-14. D2a is its sole writer, and PA TWRs are query-instant. If the operator wants it, it is `nav 10579.53, total_cash -401.88, buying_power 30783.67, available_funds 7695.92, gross_position_value 10980.06, sgov_market_value 6874.36 (VOO 10.6944 sh @ 642.80; no SGOV held), twr_1d -0.00896405, twr_7d -0.02562768, twr_mtd -0.02864948, twr_ytd -0.09791722, twr_1y -0.09791722, source 'D2a-connector'`. It must be marked as written from this record, never by a replayed D2a backfilled `completed`. Together with 12-13's carried 2026-12-11 row (see the D2a 12-13 section), that is two snapshot rows owed from this incident.
- **Not to be backfilled `completed`:** per RUNBOOK §48. The next genuine D2a run (Tue 2026-12-15 16:40 MST, or a manual re-run after re-auth; D2a is in the never-refire set) will count 2026-12-11 and 2026-12-14 as missed trading days via the D2A MISSED-TRADING-DAY COUNT (last completed `run_date` 2026-12-10). It will backfill their marks and signal marks itself.
- **Declared dependents (`ops/cadence.yaml`):** D2 (`depends_on: [D1, D2a]`) halts on the same outage. It runs its own replay after D2a's next completion and recovers once the upstream lands. D3 and the other evening routines downstream of D2 recover via their own catch-up loops after that.
- **Calendar:** one line, `UPDATE 15:45 MST Mon 12-14 D2a halted (2nd day). ...`, was added to event `ipc6qa1m373t0q8shmhs2ktlno` (description ~3.1 KB, well under the 8,192 cap). The material addition is that the park cover now misses a real session and the first trading-day snapshot is lost.
- **Metered spend:** IBKR reads only. No Parallel, FMP or HF call was made, so no `ops.web_calls` row is owed and the SEARCH GUARD was never reached.
- **Unfiled findings:** none new. The park cover carry-over is in scope for D2a's own next run (Step 0 §13.E), so no queue row is needed.

## D2 slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-14 23:15`, Denver `16:15 MST` (Monday, a trading day, after the close). D2 fired on its own cron. D2a's chain-call did not fire because D2a halted.
- **Signature:** unchanged. Reconnecting the Google-Cloud-BigQuery MCP connector with its existing sign-in was refused. Diagnostic only: `bq query` with `--project_id` returned `Invalid Credentials`. Auth class, non-waitable, so the retry ladder was not entered. The SAME-DAY IDEMPOTENCY GUARD and the CATCH-UP CHECK's `state.routine_catchup_window` read could not be issued.
- **Disposition: HALTED**, per D2's CONNECTOR-DOWN DISPOSITION. Two separate reasons apply:
  - (a) the connector cannot be read;
  - (b) the FATAL DEPENDENCY GATE would also RAISE against a live connector: D2a halted with no `ops.run_log` row, and D1 degraded with its terminal row deferred.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no ROUTER EVERY-RUN DUTIES, no STEP 1 drain, no `events.*` write, no alert, and no order or instruction created or deleted. **`Watchlist.md` was NOT edited.** The four-part B identity dedupe for the five handoffs is a BigQuery read. The CLOSED-WINDOW COHORT annotation is left for the replay, as it was on 12-13.
- **Connector-free checks run (per the limb):**
  - *Prose vs `d1_actions` cross-check, today's `Daily.md` (commit `2a39d221`): MATCH, 7 vs 7.*
    - Exits: 2 vs 2 (B:IRTC convergence target $111, 12-14 close 112.43; B:NRIX invalidation_1).
    - New B thesis handoffs: 5 vs 5. BMY (event 2026-12-14), ORKA (2026-12-14), GME (2026-12-10), FIZZ (2026-12-10), CORT (2026-12-11).
    - Add, watchlist, router and park: 0 vs 0. The block parses as YAML.
    - Every handoff's `source_research_screen_id` reads "DEFERRED (BigQuery down)". The replay must take those ids from D1's deferred-writes landings (12-13, then 12-14), not from this record.
  - *HISTORY-DEPTH PRECHECK (git half):* the clone is not shallow. `origin/main` has 2186 commits, so the window is fully visible.
    - Git's last D2 landing is still `7f1a6b3b` (D2 2026-12-10).
    - `Daily.md` commits since then: `b1d78e83` (12-13) and `2a39d221` (12-14).
    - 12-14's block already carries every unconsumed 12-13 bullet. Union both snapshots on replay and dedupe by the fields; do not double-convert.
- **Measured cost of the halt:**
  - *Broker state at 23:16Z:* `get_account_orders(show_completed=true)` = `[]` and `get_order_instructions` = `[]`. No re-craft was due, and nothing live was stranded. `state.open_orders` could not be read.
  - *Two B exits (IRTC, NRIX) NOT staged for Tue 2026-12-15.* This is the second missed session for both: they were owed for Mon 12-14. The cost is continued market exposure on two positions whose exit criteria are mechanical. No analysis is lost.
  - *Five B thesis handoffs:* the entry windows (10 trading days) close no earlier than about 12-24 (GME/FIZZ/CORT) and 12-29 (BMY/ORKA), so the slip is not yet perishable. As of D2 2026-12-10 the B router read DO-NOT-ACTIVATE (unverified tonight). If that still holds, the replay router-declines them or keeps them index-only.
  - *Item 2b ENTRY-FUNDING PAIRED SELL:* nothing is owed, because no entry BUY is working.
  - *Park conversion (item 6):* retired 2026-10-15, so no cost. The −$401.88 cover belongs to D2a §13.E (see D2a's 12-14 section).
- **Recoverable vs not:**
  - *Recoverable, the replay re-derives it:* all seven `d1_actions` bullets, from `2a39d221:Daily.md` (and `b1d78e83`) via `git show`. Re-verify exit criteria and re-measure the handoff moves (QUALIFYING-MOVE RE-MEASUREMENT) on live data. No share counts or reference prices are frozen here, on purpose.
  - *UNKNOWN, never empty:* `state.open_queue` (STEP 1 drain set), the measured-trigger set, unanswered `FUNDAMENTAL_AXIS` dates and the daily divergence outcomes. The VIX/breadth triggers D2 serviced on 12-10 may have mirrored since then. That is unknown until D2a backfills the 12-11 and 12-14 TECHNICAL_SIGNAL rows.
  - *Not recoverable:* the Tue 12-15 session timing of the two exits.
- **Owed by the replay (D2, after D2a's catch-up lands):** the ARQT/MTRN convergence-target verification carried from D1 12-13 §6; the five-handoff four-part dedupe; then the normal run.
- **Declared dependents (`ops/cadence.yaml`):** D3 and the evening routines downstream of D2 run their own catch-up loops and recover once D2's replay lands.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 16:18 MST Mon 12-14 D2 halted (2nd day) ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`.
- **Metered spend:** IBKR reads only (two). No Parallel, FMP or HF call was made, so no `ops.web_calls` row is owed and the SEARCH GUARD was never reached.
- **Unfiled findings:** none new.

## Adversarial Review Attacker slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-15 00:06`, **Denver `2026-12-14 17:06 MST` (Monday)**. The operating-plane date is **2026-12-14**.
- **Signature:** unchanged from the 12-13 attacker slot above. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. The trigger's QUEUE GATE (`CALL ops.sp_queue_gate('AR_att', ...)`) was tried once via `bq` and failed with `Cannot start a job without a project id`; `gcloud auth list` shows no credentialed accounts. Auth class, non-waitable. A gate that errors writes nothing and hands off to the full section, whose CONNECTOR-DOWN DISPOSITION requires a HALT.
- **Disposition: HALTED.** Same reasons as the 12-13 attacker slot, not restated.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no STEP 0, no due scan, no RESIDUAL SWEEP, no heal check, no transcript, queue or alert write, no sub-agents. **METERED SPEND: ZERO** (no Parallel, FMP, IBKR or HF call), so the SEARCH GUARD was never reached. **The quiet-day line was NOT emitted:** the `PENDING_REVIEW` lane is **UNKNOWN, not empty**.
- **Measured account:** the last enqueue date and the current gap remain **UNKNOWN** (both come from `events.queue_events`). The prior from the 12-13 attacker section stands, unchanged.
- **HISTORY-DEPTH PRECHECK (git half):** `git rev-parse --is-shallow-repository` = `false` (complete clone, 2,188 commits reachable from `origin/main`). `origin/main` head is `dc88bd86` (2026-12-14 23:19Z).
- **Recoverable vs not:** STEP 0, the due scan and the RESIDUAL SWEEP replay exactly. *Not recoverable:* the due-date timing of anything with `attacker_due_date` <= 2026-12-14, and its paired `orchestrator_due_date`. That window is now two days wide.
- **Cascade:** the paired orchestrator slot (~17:35 MST) will find nothing to adjudicate and must not read that as a quiet lane. Replay in order after re-auth: attacker first, then orchestrator.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 17:07 MST Mon 12-14 AR_att halted (2nd day) ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. The description had ample headroom (about 4 KB).
- **Unfiled findings:** none new.

## Adversarial Review Orchestrator slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-15 00:35`, **Denver `2026-12-14 17:35 MST` (Monday)**. The operating-plane date is **2026-12-14**.
- **Signature:** unchanged. The trigger's QUEUE GATE (`CALL ops.sp_queue_gate('AR_orc', ...)`) could not be issued: reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `bq ls` returned `Invalid Credentials`. Auth class, non-waitable, so no retry ladder ran. A gate that errors writes nothing and hands off to the full section.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE's AR_orc row. Same reasons as the 12-13 orchestrator slot, not restated. The UPSTREAM-HALT LIMB does not apply as such (it covers a fire whose own pre-flight passes); this fire's own pre-flight failed.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no dependency gate, no STEP 0 / 0.5, no due scan, no RESIDUAL SWEEP, no NOTICE-CLOSE PASS, no grading, echo check or artifact-drift resolve. No sub-agents were spawned. **METERED SPEND: ZERO** (no Parallel, FMP, IBKR or HF call), so the SEARCH GUARD was never reached. **The quiet-day line was NOT emitted:** the `attacker-complete` backlog is **UNKNOWN, not empty**.
- **Upstream note:** the paired attacker slot halted at 17:06 MST (section above), so nothing new could have reached `attacker-complete` today.
- **HISTORY-DEPTH PRECHECK (git half):** `git rev-parse --is-shallow-repository` = `false` (2,190 commits reachable from `origin/main`). `origin/main` head is `28cf1d40`.
- **Recoverable vs not:** everything is recoverable exactly; the due predicate is `<= today`. Only the timing slips (now two days). Queue-driven and not `catchup_safe`: no replay owed. The next regular fire picks it up, **after** the attacker's fire.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 17:37 MST Mon 12-14 AR_orc halted (2nd day; ...)`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. Not a material escalation.
- **Unfiled findings:** none new.

## D3 slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-15 00:46`, **Denver `2026-12-14 17:46 MST` (Monday)**. The operating-plane date is **2026-12-14**, not the UTC 12-15. D3 (Calendar Hygiene) fired on schedule (cron `45 0 * * 1,2,3,4,5`).
- **Signature:** unchanged. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so neither the SAME-DAY DOUBLE-RUN GUARD read of `ops.run_log` nor the `state.trading_day_today` anchor could be issued. Diagnostic only: `bq query` returned `Cannot start a job without a project id`, and `gcloud auth list` showed no credentialed accounts. This is the auth class, which is non-waitable, so no retry ladder ran.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE's D3 row (HALT, `catchup_safe`). The FATAL dependency gate (`sp_assert_deps('D3', ['D2'])`) would also RAISE against a live connector, because D2 halted at 16:18 MST (section above) with no `ops.run_log` row.
- **Not done:** the same list as the 12-13 D3 section, not restated. In short: no `ops.run_log` row (not even `started`), no BigQuery read or write of any kind, no order or instruction created or deleted, and no sub-agents. **METERED SPEND:** IBKR reads only (two). No Parallel, FMP or HF call was made, so no `ops.web_calls` row is owed and the SEARCH GUARD was never reached (no `[Routine paused]` email). **The quiet-day line was NOT emitted:** `state.open_queue`, `state.open_orders` and every monitor view are **UNKNOWN, not clean**.
- **Connector-free reads (read-only):**
  - *IBKR at ~00:47Z:* `get_account_orders(show_completed=true)` = `[]` and `get_order_instructions` = `[]`. Nothing is live to garbage-collect, re-craft or pre-fill re-check. Monday's session ran with no Claude order staged (D2a/D2 halted), so no order could have filled or expired today. A pending `state.open_orders` row with no live instruction is still possible, because the registry is unreadable.
  - *Calendar walk (next 90 days, `[Claude]` full text):* the only `[Claude]` event is this incident's own `ATTENTION — RE-AUTH BigQuery connector` event (`ipc6qa1m373t0q8shmhs2ktlno`), which correctly stays until a pre-flight passes. No legacy analysis event and no `Confirm order` event exist. The operator's quarterly re-auth reminder (2027-01-01) has no `[Claude]` prefix and is not D3's to touch.
  - *Display timezone:* the primary calendar's `timeZone` still reads `America/Toronto`. Nothing was written. The replay's DISPLAY-TIMEZONE DETECTION handles it.
  - *HISTORY-DEPTH PRECHECK (git half):* `git rev-parse --is-shallow-repository` = `false` (2,192 commits reachable from `origin/main`). `origin/main` head is `8921a660`. The golden-scenario change-set needs D3's last `completed` timestamp from `ops.run_log`, so it was not computed. That window now spans two missed D3 fires, so the replay should expect a larger flagged set.
- **Recoverable vs not:** everything is recoverable, as on 12-13. `state.go_without_order` is anchored to D3's own last completion (`bigquery/105`), so GOs logged across both missed nights stay in window. Only the timing slips.
- **Recovery:** D3 is `catchup_safe`, so the catch-up path replays it after re-auth. It must land **after** D2's replay, because the dependency gate requires D2 `completed` for the day. `ops/cadence.yaml` declares no `depends_on` consumer of D3, so no dependent replay is owed. The next regular fire is Tue 2026-12-15 17:45 MST.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 17:48 MST Mon 12-14 D3 halted (2nd day; ...)`, added to event `ipc6qa1m373t0q8shmhs2ktlno` (about 4.8 KB, well under the cap). It is not a material escalation.
- **Unfiled findings:** none new.

## SL2 slot, 2026-12-14: HALTED (second day of the incident), hosted SL5 and SL3 not run

- **Clock at pre-flight:** UTC `2026-12-15 01:05`, **Denver `2026-12-14 18:05 MST` (Monday)**. The operating-plane date is **2026-12-14**. SL2 fired on schedule.
- **Signature:** unchanged. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `bq query` returned `Cannot start a job without a project id` (and `Invalid Credentials` with `--project_id`), and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable, so no retry ladder ran.
- **Disposition: HALTED**, per SL2's own CONNECTOR-DOWN DISPOSITION. The FATAL `ops.sp_assert_arsenal_enabled('SL2')` gate cannot be evaluated, so the owner's `ops.arsenal_control` kill-switch is treated as possibly SET. **Hosted SL5 and SL3 were not run either.** Hosting needs BigQuery to be reachable, and both read and write only BigQuery.
- **Not done:** no `ops.run_log` row (not even `started`), no `sp_auto_resolve_alerts`, no `PENDING_DRAFT` scan, and no CLOSE YOUR OWN PRIOR NOTICES read. That step is deferred, not waived, and it carries to the next healthy fire. No sub-agents were spawned, and no Parallel, FMP, IBKR or HF call was made, so **METERED SPEND: ZERO** and the SEARCH GUARD was never reached. **The no-op line "No strategy-draft/revise/post-mortem tasks due." was NOT emitted:** the `PENDING_DRAFT` lane is **UNKNOWN, not empty**.
- **Recoverable vs not:** everything is recoverable. SL2 reads no connector except BigQuery, so a replay loses nothing. Only the timing slips.
- **Recovery:** the next SL2 fire (Tue 2026-12-15 18:05 MST) drains any due `PENDING_DRAFT` items (it uses `due_date <= today`, so a missed day is absorbed) and hosts SL5, which is not `catchup_safe`. SL3 is `catchup_safe`, and OPS2 catches it up inline.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 18:06 MST Mon 12-14 SL2 halted (2nd day) ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno` (about 5 KB, well under the cap). It is not a material escalation.
- **Answer to the W5 unfiled finding above (no SL2 section for 12-13):** the gap is expected. SL2's CONNECTOR-DOWN DISPOSITION says a halted SL2 slot "owes **no halt-record repo file**" (WHAT A HALTED SL2 SLOT OWES), because SL2 observes nothing perishable outside BigQuery. The 12-13 SL2 slot's calendar line is its complete record. This section is added only to answer that finding. The W4 half of the finding still stands for OPS0 intake.
- **Unfiled findings:** none new.

## OPS2 slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-15 04:15`, **Denver `2026-12-14 21:15 MST` (Monday)**. The operating-plane date is **2026-12-14**. OPS2 (Catch-up Executor) fired on schedule (cron `15 4 * * 1-5`).
- **Signature:** unchanged. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused. Diagnostic only: `bq query --project_id=stock-trading-498512` returned `Invalid Credentials`, and `gcloud auth list` showed no credentialed accounts. Auth class, non-waitable, so no retry ladder ran.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE (OPS0, OPS2 row: HALT, not `catchup_safe`). The SAME-DAY DOUBLE-RUN GUARD, the `state.trading_day_today` anchor, `sp_auto_resolve_alerts`, STEP 0 (`sp_backfill_run_log_from_markers`), STEP 1 (`state.catchup_refire_readiness`) and STEP 1a (`PENDING_QUALIFICATION` lead-readiness) all need BigQuery, and so does every routine OPS2 could host (each would itself halt under its own row of the table).
- **Not done:** no `ops.run_log` row (not even `started`), no `events.decision_log` heartbeat, no `ops.catchup_refire_log` row, no `catchup_caught_up` alert. No routine was hosted inline. No sub-agents were spawned, and no Parallel, FMP, IBKR, Calendar-probe, Gmail or HF call was made beyond the calendar update below. **METERED SPEND: ZERO. No Parallel, web_search, web_fetch, FMP or HF call by the orchestrator or ANY sub-agent — an honest zero, not an omission.** No `ops.web_calls` row is owed, and the SEARCH GUARD was never reached (no `[Routine paused]` email).
- **Never read this as a quiet night:** the miss feed is **UNKNOWN, not empty**. By this record it should hold at least W1/W2/W3 (2026-W50), M1R, D1 (12-13 and 12-14: a degraded D1 writes no `run_log` row), D3 and SL3 (12-13 and 12-14), and W5/W4 behind them. None of them could have run tonight anyway: every one is BigQuery-first.
- **Recoverable vs not:** everything is recoverable. `state.catchup_refire_readiness` is a current-state view, and OPS2 writes no suppression row for anything it did not run, so the first OPS2 fire after re-auth sees the full backlog and works through it N=4 per night, oldest first, with OPS0's 22:30 residual email covering the rest. One timing caveat for recovery: the yesterday-tier bridge for D1/D3/SL3 ages out, so the 12-13 daily-tier misses may have already left the feed by then and book as permanent misses in `state.cadence_watch`. That is the expected dead-man signature for this outage, not a fresh fault.
- **Recovery:** OPS2 is not `catchup_safe`, so no replay is owed. The next regular fire is Tue 2026-12-15 21:15 MST. `ops/cadence.yaml` declares no `depends_on` consumer of OPS2, so no dependent replay is owed.
- **HISTORY-DEPTH (git half):** `git rev-parse --is-shallow-repository` = `false`. `origin/main` head is `edd130ee`.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 21:16 MST Mon 12-14 OPS2 halted ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno`. It is not a material escalation.
- **Unfiled findings (owner: OPS0 intake) — FILED 2026-12-15:** neither this file nor the calendar event has an OPS2 line for operating date 2026-12-13 (the Mon 2026-12-14 04:15 UTC fire). Either that fire did not happen or it halted without landing its record. Check the trigger history for OPS2 at intake. `ops.alerts` is unreachable, so nothing was filed.

## OPS0 slot, 2026-12-14: HALTED (second day of the incident)

- **Clock at pre-flight:** UTC `2026-12-15 04:31`, **Denver `2026-12-14 21:31 MST` (Monday)**. The operating-plane date is **2026-12-14**. OPS0 (Cadence Watchdog) fired on schedule.
- **Signature:** unchanged. Reconnecting the Google-Cloud-BigQuery connector with its existing sign-in was refused, so it needs a fresh sign-in. Diagnostic only: `bq query` returned `Cannot start a job without a project id`, and `gcloud auth list` showed no credentialed accounts. This is the auth class, which waiting does not fix, so no retry ladder ran.
- **Disposition: HALTED**, per the FLEET CONNECTOR-DOWN DISPOSITION TABLE (OPS0, OPS2 row). No `ops.run_log` row (not even `started`), no `ops.alerts` row, no `events.decision_log` heartbeat, no `ops.catchup_refire_log` row.
- **Steps not performed, state UNKNOWN (not "nothing pending"):** STEP 1/2 (`state.catchup_refire_readiness`), STEP 2b (never-refire manual-rerun notices; per this record D2a and D2 have halted on 12-13 and 12-14, so notices are owed for both days), STEP 2c (`state.staged_order_reconciliation_overdue`), STEP 4(f) (needs `ops.run_log`), STEP 5 (web-call coverage, FMP budget), and the UNFILED-FINDINGS INTAKE, which runs on OPS0's first run after re-auth and must cover every `## Unfiled findings` bullet in this file and the D1 deferred-writes records for 12-13 and 12-14. STEP 3 is not due (Monday).
- **STEP 4 (git landing sweep), git half only (it needs no connector):** `git rev-parse --is-shallow-repository` = `false` (the clone is complete). After `git fetch --prune`, `origin/main` = `019acd80`, and **every `origin/claude/*` ref is an ancestor of `origin/main`. There are zero stranded candidates.** On that evidence, (c)/(e) would have raised and resolved nothing.
- **METERED SPEND: ZERO.** No Parallel, web_search, web_fetch, FMP, IBKR or HF call was made by the orchestrator or any sub-agent. This is an honest zero, not an omission. One sub-agent made the calendar update below and nothing else. No `ops.web_calls` row is owed, and the SEARCH GUARD was never reached.
- **Recoverable vs not:** everything is recoverable. Each OPS0 read is a current-state view, and STEP 2b's notices are re-derived nightly, so the first OPS0 run after re-auth sees what tonight would have seen. OPS0 is not `catchup_safe`, so no replay is owed. The next regular fire is Tue 2026-12-15 21:30 MST. `ops/cadence.yaml` declares no `depends_on` consumer of OPS0, so no dependent replay is owed.
- **Not to be backfilled `completed`** (RUNBOOK §48).
- **Calendar:** one line, `UPDATE 21:32 MST Mon 12-14 OPS0 halted ...`, added to event `ipc6qa1m373t0q8shmhs2ktlno` (~3.4k chars, under the cap). It is not a material escalation.
- **Unfiled findings:** none new.
