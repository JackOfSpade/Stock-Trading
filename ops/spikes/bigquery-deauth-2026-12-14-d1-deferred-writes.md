# BigQuery connector de-auth, 2026-12-14: D1's deferred writes (second day)

**Status: LANDED 2026-12-15 by the D1 2026-12-15 run (see the section at the end).** Author: Claude (agent), D1 run of 2026-12-14 (Monday), DEGRADED MODE.
This file changes no live BigQuery object and no trigger. It exists so the writes D1 could not make on
2026-12-14 survive `Daily.md`'s next overwrite.

**Incident record:** `ops/spikes/bigquery-deauth-2026-12-13-w1-halt-record.md` (the same incident, first detected by
W1 at 2026-12-13 00:38 MST). That file now carries a short D1 2026-12-14 section pointing here. The previous day's
D1 record is `ops/spikes/bigquery-deauth-2026-12-13-d1-deferred-writes.md`. **Land that one first, then this one.**

Every deferred `decision_log` row here is **GENERATED, DIGEST-GUARDED SQL** in the sibling directory
`ops/spikes/bigquery-deauth-2026-12-14-d1-deferred/`. A landing session issues those files verbatim and
reconstructs nothing.

**Read first:** `ops/RUNBOOK.md` §26; `Claude_Task_Plan.md` §Observability → connector pre-flight; and `Daily.md`
for 2026-12-14 (`git show <the D1 2026-12-14 commit>:Daily.md` once it has been overwritten).

---

## 1. What happened

- **The failure.** At D1's connector pre-flight, **2026-12-14 ~15:01 MST (22:01Z)**, the `Google-Cloud-BigQuery`
  MCP server was still listed as requiring authentication. A reconnect with its existing sign-in was refused.
  As a diagnostic only, `bq --project_id=stock-trading-498512 query` returned `Invalid Credentials`.
- **The diagnosis.** Auth class: the RE-AUTH branch, NON-WAITABLE. The retry ladder was not entered. This is the
  incident that began on 2026-12-13, now in its second day.
- **The scope.** Every other connector answered:
  - IBKR: `get_account_summary` returned `net_liquidation` 10581.06.
  - Google Calendar: read and updated the existing event.
  - Parallel Search, FMP and Hugging Face answered.
  - The key-less Nasdaq and SEC EDGAR endpoints answered.
- **Channel.** The existing `[Claude] ATTENTION — RE-AUTH BigQuery connector` event (id `ipc6qa1m373t0q8shmhs2ktlno`)
  gained one line. Its label reads 15:08 MST, but it was written at about 15:02. The description is about 3 KB,
  well under the cap, and no second event was created.

**Disposition.** D1 ran in **DEGRADED MODE**:
- the book and marks came from IBKR;
- the regime, router state, kill state and the known B convergence targets were carried from the 2026-12-10
  `Daily.md`, via 2026-12-13;
- every BigQuery side-write is deferred to §3.

The research output in `Daily.md` is complete.

## 2. Recovery procedure

1. **Re-auth (owner, no code change).** Re-consent the Google/BigQuery connector in claude.ai connector settings
   (RUNBOOK §26), and verify it with any `state.*` read.
2. **Land the 2026-12-13 record first, then §3 here, in order, verbatim from the files.** Check idempotency first:
   if a D1 row already exists for `entry_date = 2026-12-14` (a `research-screen` single-name or sector row, or an
   `add-candidate-review` row), do not duplicate it; mark it SUPERSEDED BY EVENTS here. A re-issued `call.sql`
   returns `already_present`; it does not duplicate.
3. **D1's declared dependents.**
   - **D2** (`depends_on: [D1, D2a]`) consumes `Daily.md` and its `d1_actions`. It halts while the connector is
     down, runs its own catch-up loop, and recovers once the upstream catch-up lands.
   - Today's `d1_actions` carries every unconsumed item from 12-13 (IRTC, NRIX, GME, FIZZ, CORT) plus BMY and ORKA.
     D2 needs only the latest `Daily.md`.
   - D2 must run the B four-part identity dedupe (fields `(item_type, strategy, ticker, qualifying_event_date)`) for
     all five handoffs before enqueueing, because each could appear in both days' actions.
   - Each handoff's `source_research_screen_id` is the entry_id returned by its own day's
     `single_name_screen/call.sql`:
     - 12-13's row covers GME, FIZZ and CORT;
     - 12-14's row covers BMY and ORKA.
   - D2a and D3 recover on their own catch-up paths per RUNBOOK §26.
4. **Run log.** D1 is `catchup_safe`. This degraded run writes no `ops.run_log` row, so the slot reads as missed.
   Two outcomes are acceptable:
   - The catch-up replay lands a normal D1 row, and its same-day guard then sees `completed`.
   - `ops.sp_backfill_run_log_from_markers` self-heals the slot from this run's commit marker.
   §3.8 is landed only if neither has happened.
5. **Expected signature, not new bugs.** `missed_run` and staleness alerts for D1, D2a, D2 and D3 on 12-13 and 12-14
   are expected once BigQuery returns. Resolve them with a note pointing at this file and the incident record.

## 3. The deferred writes

Directory: `ops/spikes/bigquery-deauth-2026-12-14-d1-deferred/`. Issue every `.sql` file VERBATIM, one at a time,
through `execute_sql`, and never retype one. Each `decision_log` call is digest-checked by
`ops.sp_log_decision_checked`. A `REFUSED, digest mismatch` means nothing was written, so re-issue the same file.

| # | Target | Files, in order | Notes |
|---|---|---|---|
| 1 | `events.decision_log` `research-screen` (`single-name-move`, FULL) | `single_name_screen/call.sql`, then `readback.sql` | 18,303 bytes, unsplit, sha256 `b210cfba…`. Source `single.json` is alongside. Passes BMY and ORKA; 9 `rejected_notable`; compact codes for 127 more. |
| 2 | `events.decision_log` `research-screen` (`sector-move`) | `sector_screen/call.sql`, then `readback.sql` | sha256 `a076411e…`. XLC and XLK passed. |
| 3 | `events.decision_log` `add-candidate-review` | `add_candidate_review/call.sql`, then `readback.sql` | sha256 `a9489bf3…`. 23 tickers evaluated, 0 flagged, 23 `declined_hard_gate` because `invalidation_status` was unreadable. |
| 4 | `events.regime_events` `TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT` = 46.91 for **2026-12-14** | `breadth_regime_event.sql` | **Check `(as_of_date, scope, key)` absent first**: a plain VALUES insert has no guard. Land 12-13's 2026-12-11 row (49.10) first. |
| 5 | `ops.heartbeat` `loop:park_allocator` | inline §3.6 | The pin itself could not be read. |
| 6 | `ops.web_calls` | build from §5 | Per-call tally. |
| 7 | `ops.run_log` start + end | inline §3.8 | Only if no D1 `completed` row exists for 2026-12-14. |

**Not deferred, by design:**
- **Paper book J (`events.news_reaction_calls` / `_marks`)** is not deferred, for the same reason as 12-13 (see that
  record's §3):
  - The last recorded readiness (588 realized calls, net_mu −0.52%) meets the 2026-12-12 COST STOP disjunct, so the
    book is treated as STOPPED.
  - No headlines, readers or calls were run.
  - The next BigQuery-live D1 evaluates the futility query mechanically.
- **Marks self-heal** on the next D1's 14-day re-ingest.

### 3.6 Park pin heartbeat

`state.park_policy_current` and `state.park_menu` were unreadable, so the VOO-only pin could not be VERIFIED. IBKR
shows idle capital in VOO only (10.6944 sh), which is consistent with the pin but is not a read of it.

```sql
INSERT INTO `stock-trading-498512.ops.heartbeat` (source, note)
VALUES ('loop:park_allocator', 'D1 2026-12-14 DEGRADED: pin not verifiable (BigQuery de-authed, day 2); IBKR shows idle capital in VOO only. Landed late from ops/spikes/bigquery-deauth-2026-12-14-d1-deferred-writes.md');
```

### 3.8 `ops.run_log`

```sql
BEGIN
  CALL `stock-trading-498512.ops.sp_routine_start`('D1', DATE '2026-12-14',
    'session_018igQFyJxo8U4oB994iyhLy', 'claude/loving-cori-gfil6s',
    'Read Claude_Task_Plan.md. Perform D1 — deep research.');
EXCEPTION WHEN ERROR THEN SELECT @@error.message;
END;
```

```sql
BEGIN
  CALL `stock-trading-498512.ops.sp_routine_end`('D1', DATE '2026-12-14', 'completed',
    'session_018igQFyJxo8U4oB994iyhLy', 'claude/loving-cori-gfil6s', 0,
    'DEGRADED MODE (day 2): BigQuery MCP connector de-authed at pre-flight (reconnect refused; non-waitable RE-AUTH branch, ladder not entered). Research completed; all BigQuery side-writes deferred to ops/spikes/bigquery-deauth-2026-12-14-d1-deferred-writes.md.',
    'DEGRADED RUN, COMPLETE RESEARCH OUTPUT. rows_written=0 is literal. Exits: IRTC (convergence, re-confirmed 112.43), NRIX (carried). B handoffs: BMY, ORKA new; GME, FIZZ, CORT carried. See the ledger for the research-screen, add-candidate-review, breadth and web_calls rows.');
EXCEPTION WHEN ERROR THEN SELECT @@error.message;
END;
```

## 4. What this run could not do at all (not deferrable)

- **Re-read and decide on BigQuery state:**
  - `state.trading_day_today`: today came from the America/Denver system clock. Mon 2026-12-14 is a session.
  - `state.current_positions`: convergence targets for every B tranche except IRTC ($111), RVMD ($188) and AZO
    ($3,237.06); time-exit dates; `invalidation_status`.
  - `perf.kill_flags`, `analytics.b_pairwise_correlation`, `state.price_level_criterion_drift`,
    `state.current_regime` and `ops.alerts`.
- **The ARQT / MTRN convergence question (carried).** ARQT closed 32.06 and MTRN 200.61 on 12-14, both slightly
  below their 12-11 closes. Whether either crossed its target is still open, and the first BigQuery-live D1 sweep
  settles it mechanically.
- **The CROSS-ROW CLOSE-CHAIN durable query.** It was done by hand against the 2026-12-13 deferred row. Hits:
  - PFG: carried as unresolved.
  - LNC: a different, theme-coded session.
- **The B four-part identity dedupe** for BMY, ORKA, GME, FIZZ and CORT is left to D2 (see §2).
- **The ChartRow cross-check** could not confirm the breadth row. ChartRow still stated session 12-11 on the late
  re-read (about 17:45 ET). The row is not an exact repeat and the bar rule passes, so this is
  `chartrow_unconfirmed=lag session 2026-12-11`, a publish-time race and not an in-run issue (plan EQUITY-BREADTH
  step 2). Separately, no ChartRow 12-10 count is on record, so the lagged gap is uncomputable this run.
- **IN-RUN ISSUE REPORTING** (`ops.sp_report_run_issue`) was unreachable. Findings are in §6.

## 5. Metered calls owed to `ops.web_calls`

| Leg | Provider | Calls | Notes |
|---|---|---|---|
| Developments + held news (sub-agent) | parallel | 8 `web_search`, all ok | 1 geopolitics and deals, 3 market close (one over the 2-per-subject brief), 2 scheduled events, 1 commentary, 1 held positions (EXPE, NRIX, SM, combined held tickers) |
| Single-name event ID (sub-agent) | parallel | 7 `web_search`, all ok | 3 batched name calls, 1 theme call, 3 follow-ups |
| Issuer-source check (main) | parallel | 1 `web_search` | BMS LIBREXIA Stroke release and Oruka EVERLAST-A release |
| Breadth | parallel | 2 `web_fetch` (3 URLs, then 1 URL) | Barchart `$S5TH` ok (17:00 ET); EODData pre-close 15:50 ET (not used); ChartRow lag on both reads |
| Sector driver (Brent) | fmp | 1 `commodities-historical-price-eod-light` BZUSD 12-10..12-14 | |
| USAR cap rail | fmp | 1 `company` `profile-symbol` | Cap $0.72B against Nasdaq's $2.43B |
| HF capability check | hf | 1 `hf_fs` call: `search hf://papers` (cross-session consistency battery) + `ls hf://papers/daily/latest` | The daily listing was read: NO CAPTURE |
| Discovery, EDGAR, earnings calendar | none | 0 | Key-less curl only, so no row is owed |

The per-call query strings are in the run's scratch files, which are ephemeral. This table is the durable tally.

## 6. Unfiled findings (`ops.alerts` unreachable; RUNBOOK §26 step 4, OPS0 intake) — FILED 2026-12-15

- **Owner D2 (on re-auth), warning: five B thesis handoffs now span two `Daily.md` files.** GME, FIZZ and CORT
  appear in both 12-13's and 12-14's `d1_actions`. The four-part identity dedupe on fields must hold so each is
  enqueued once. CORT's and GME's 10-trading-day windows (anchors 12-11 and 12-10) are aging while D2 is halted.
- **Owner D2 (on re-auth), warning, carried: verify the ARQT and MTRN convergence targets** against their 12-11
  closes (32.15 and 203.43) and their 12-14 closes (32.06 and 200.61).
- **Owner D1 (screen tooling), info: BRK/A and BRK/B returned no data from Nasdaq's chart endpoint on the hyphen
  form too** (`Symbol not exists`). The plan's class-share limb says the hyphen form is "not yet verified on the
  API". It is now verified not to work, and IBKR is the working path (`BRK B` 72063691, `BRK A` 5222).
- **Owner D1 (screen tooling), info: EDGAR pacing fixed the 12-13 rate-limit miss.** A paced batch (`--rate 6/s`,
  parallelism 2) read all 135 submissions on the first pass.
## LANDED 2026-12-15 (D1 2026-12-15 run, BigQuery live again)

The `ops.run_log` rows for D1 2026-12-13 and 2026-12-14 had already been auto-backfilled `completed` from their commit markers
(05:15Z on 12-14 and 12-15), so the catch-up path would never have replayed them. The D1 2026-12-15 run therefore landed
both days' files verbatim, 12-13 first, through a sub-agent issuing each file whole. Every `call.sql` returned `written`
with the expected digest, and every readback returned one row.

| Day | single-name | sector | add-candidate-review | breadth |
|---|---|---|---|---|
| 2026-12-13 | `2bdf9551-56d2-4e27-92ee-963e3fe56d75` | `52fb5134-11ea-4119-b8ea-e12eb44f963f` | `18f88d06-8ce7-46e4-834a-d63fe3acf736` | 49.10 for 2026-12-11 (absent before, inserted) |
| 2026-12-14 | `e2804cf2-e27b-4ebd-a04d-2ebb20dfc95a` | `570433c6-5459-40fa-9d1b-9f8020efdee0` | `7f6bd84d-67a7-45f2-9dda-7a11b2294b85` | 46.91 for 2026-12-14 (absent before, inserted) |

**Not landed, deliberately:**
- The `ops.heartbeat` rows: today's run wrote its own verified-pin heartbeat.
- The `ops.run_log` start/end rows: a `completed` row already exists for each day.
- The `ops.web_calls` tallies: only per-leg counts survive, not per-call rows, so they are left as the durable tally in §5.

The backfill gap was reported as in-run issue `degraded_d1_marker_backfilled_completed`. The `## Unfiled findings` sections
are left for OPS0's UNFILED-FINDINGS INTAKE.
