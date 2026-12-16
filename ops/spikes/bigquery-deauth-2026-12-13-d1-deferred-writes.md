# BigQuery connector de-auth, 2026-12-13: D1's deferred writes

**Status: LANDED 2026-12-15 by the D1 2026-12-15 run (see the section at the end).** Author: Claude (agent), D1 run of 2026-12-13 (Sunday), DEGRADED MODE.
This file changes no live BigQuery object and no trigger. It exists so the writes D1 could not make on
2026-12-13 survive `Daily.md`'s next overwrite.

**Incident record:** this outage's per-incident record is `ops/spikes/bigquery-deauth-2026-12-13-w1-halt-record.md`
(W1 detected it first, at 00:38 MST). That file carries a short D1 section pointing here. Later halting slots
should keep appending to THAT file, not this one.

Every deferred `decision_log` row here is **GENERATED, DIGEST-GUARDED SQL** in the sibling directory
`ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/`. A landing session issues those files verbatim and
reconstructs nothing.

**Read first:** `ops/RUNBOOK.md` §26; `Claude_Task_Plan.md` §Observability → connector pre-flight; and
`Daily.md` for 2026-12-13 (`git show <the D1 2026-12-13 commit>:Daily.md` once it has been overwritten).

---

## 1. What happened

- **The failure.** At D1's connector pre-flight, **2026-12-13 ~15:02 MST (22:02Z)**, the
  `Google-Cloud-BigQuery` MCP server was listed as requiring authentication. A reconnect attempt (a ToolSearch
  naming the server) was refused with its existing sign-in. As a diagnostic only, `gcloud auth list` showed no
  credentialed accounts, and `bq query` returned `Cannot start a job without a project id`.
- **The diagnosis.** Auth class: the RE-AUTH branch, NON-WAITABLE. The retry ladder was not entered. This is the
  same incident W1, W2, W3 and M1R halted on earlier today.
- **The scope.** Every other connector answered:
  - IBKR: `get_account_summary` returned `net_liquidation` 10703.78.
  - Google Calendar: read and updated the existing event.
  - Parallel Search, FMP and Hugging Face answered.
  - The key-less Nasdaq and SEC EDGAR endpoints answered.
- **Channel.** The existing `[Claude] ATTENTION — RE-AUTH BigQuery connector` event (id
  `ipc6qa1m373t0q8shmhs2ktlno`) gained one line, `UPDATE 15:03 MST D1 degraded (...)`. The description was well
  under the cap, and no second event was created.

**Disposition.** D1 ran in **DEGRADED MODE**:
- the book and marks came from IBKR;
- the regime, router state, kill state and the B convergence targets that were known came from the 2026-12-10
  `Daily.md`;
- every BigQuery side-write is deferred to §3.

The research output in `Daily.md` is complete.

## 2. Recovery procedure

1. **Re-auth (owner, no code change).** Re-consent the Google/BigQuery connector in claude.ai connector settings
   (RUNBOOK §26), and verify it with any `state.*` read.
2. **Land §3 in order, verbatim from the files.** Check idempotency first: if a D1 row already exists for
   `entry_date = 2026-12-13` (`research-screen` single-name or sector, or `add-candidate-review`), do not
   duplicate it; mark it SUPERSEDED BY EVENTS here.
3. **D1's declared dependents.**
   - **D2** (`depends_on: [D1, D2a]`) consumes this `Daily.md` and its `d1_actions`. It halts while the connector
     is down, runs its own catch-up loop, and recovers once the upstream catch-up lands. It must run the B
     four-part identity dedupe for GME/FIZZ/CORT (fields `(item_type, strategy, ticker, qualifying_event_date)`)
     before enqueueing.
   - The thesis handoffs' `source_research_screen_id` is the entry_id `single_name_screen/call.sql` returns on
     landing.
   - D2a and D3 recover on their own catch-up paths per RUNBOOK §26.
4. **Run log.** D1 is `catchup_safe`. This degraded run writes no `ops.run_log` row, so the slot reads as missed.
   Two outcomes are acceptable:
   - The catch-up replay lands a normal D1 row, and its same-day guard then sees `completed`.
   - `ops.sp_backfill_run_log_from_markers` self-heals the slot from this run's commit marker.
   §3.8 is landed only if neither has happened.
5. **Expected signature, not new bugs.** `missed_run` and staleness alerts for D1, D2a, D2 and D3 are expected
   once BigQuery returns. Resolve them with a note pointing at this file and the incident record.

## 3. The deferred writes

Directory: `ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/`. Issue every `.sql` file VERBATIM, one at a time,
through `execute_sql`, and never retype one. Each `decision_log` call is digest-checked by
`ops.sp_log_decision_checked`. A `REFUSED, digest mismatch` means nothing was written, so re-issue the same file.

| # | Target | Files, in order | Notes |
|---|---|---|---|
| 1 | `events.decision_log` `research-screen` (`single-name-move`, FULL) | `single_name_screen/call.sql`, then `readback.sql` | 22,139 bytes, unsplit, sha256 `8f52cf92…`. Source `single.json` is alongside. Passes GME, FIZZ, CORT; 14 `rejected_notable`; compact codes for 164 more. |
| 2 | `events.decision_log` `research-screen` (`sector-move`) | `sector_screen/call.sql`, then `readback.sql` | sha256 `60d840d1…`. XLE and XLU passed. |
| 3 | `events.decision_log` `add-candidate-review` | `add_candidate_review/call.sql`, then `readback.sql` | sha256 `df308808…`. 23 tickers evaluated, 0 flagged, 23 `declined_hard_gate` because `invalidation_status` was unreadable. |
| 4 | `events.regime_events` `TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT` = 49.10 for **2026-12-11** | `breadth_regime_event.sql` | **Check `(as_of_date, scope, key)` absent first**: a plain VALUES insert has no guard. Escapes use no `''`. |
| 5 | `ops.heartbeat` `loop:park_allocator` | inline §3.6 | The pin itself could not be read. |
| 6 | `ops.web_calls` | build from §5 | Per-call tally. |
| 7 | `ops.run_log` start + end | inline §3.8 | Only if no D1 `completed` row exists for 2026-12-13. |

**Not deferred, by design:**
- **Paper book J (`events.news_reaction_calls` / `_marks`).** The book is treated as STOPPED by the 2026-12-12 COST
  STOP. The futility query could not run, but the last recorded readiness (D1 2026-12-10: 588 realized calls,
  net_mu −0.52%) already meets the stop's `n_realized >= 300 AND net_mu <= 0` disjunct. The book has never been
  ready, so no `PENDING_QUALIFICATION` item is expected. So no headlines were fetched, no readers were run and
  no calls exist to land. The next BigQuery-live D1 evaluates the query mechanically. If it unexpectedly reads
  `stopped = FALSE`, today's calls are simply absent: the book is append-only, and a missed day costs only
  observations. See §6.
- **Marks self-heal** on the next D1's 14-day re-ingest.

### 3.6 Park pin heartbeat

`state.park_policy_current` and `state.park_menu` were unreadable, so the VOO-only pin could not be VERIFIED. IBKR
shows idle capital in VOO only (10.6944 sh), which is consistent with the pin but is not a read of it.

```sql
INSERT INTO `stock-trading-498512.ops.heartbeat` (source, note)
VALUES ('loop:park_allocator', 'D1 2026-12-13 DEGRADED: pin not verifiable (BigQuery de-authed); IBKR shows idle capital in VOO only. Landed late from ops/spikes/bigquery-deauth-2026-12-13-d1-deferred-writes.md');
```

### 3.8 `ops.run_log`

```sql
BEGIN
  CALL `stock-trading-498512.ops.sp_routine_start`('D1', DATE '2026-12-13',
    'session_018igQG3LLmNmXyfjGyxxePt', 'claude/loving-cori-rszsqs',
    'Read Claude_Task_Plan.md. Perform D1 — deep research.');
EXCEPTION WHEN ERROR THEN SELECT @@error.message;
END;
```

```sql
BEGIN
  CALL `stock-trading-498512.ops.sp_routine_end`('D1', DATE '2026-12-13', 'completed',
    'session_018igQG3LLmNmXyfjGyxxePt', 'claude/loving-cori-rszsqs', 0,
    'DEGRADED MODE: BigQuery MCP connector de-authed at pre-flight (reconnect refused; non-waitable RE-AUTH branch, ladder not entered). Research completed; all BigQuery side-writes deferred to ops/spikes/bigquery-deauth-2026-12-13-d1-deferred-writes.md.',
    'DEGRADED RUN, COMPLETE RESEARCH OUTPUT. rows_written=0 is literal. Exits: IRTC (convergence), NRIX (carried). B handoffs: GME, FIZZ, CORT. See the ledger for the research-screen, add-candidate-review, breadth and web_calls rows.');
EXCEPTION WHEN ERROR THEN SELECT @@error.message;
END;
```

## 4. What this run could not do at all (not deferrable)

- **Re-read and decide on BigQuery state:**
  - `state.trading_day_today`: today came from the America/Denver system clock. 2026-12-13 is a Sunday; the last
    session was Fri 12-11.
  - `state.current_positions`: convergence targets for every B tranche except IRTC ($111), RVMD ($188) and AZO
    ($3,237.06), which are known from the 12-10 file, plus time-exit dates and `invalidation_status`.
  - `perf.kill_flags`, `analytics.b_pairwise_correlation`, `state.price_level_criterion_drift`,
    `state.current_regime` and `ops.alerts`.
- **The ARQT / MTRN convergence question.** ARQT rose 8.98% to 32.15 and MTRN 6.98% to 203.43 on 12-11. On 12-10
  both were further from their targets than RVMD's 3.7%, so a crossing cannot be ruled out. The first BigQuery-live
  D1 sweep settles it mechanically.
- **The CROSS-ROW CLOSE-CHAIN durable query.** It was done by hand against the 2026-12-10 `Daily.md`. Hits:
  - CORT: a different event, and the pre-open anchor is measured on its own session;
  - VKTX and PFG: their rejections are carried forward.
- **The B four-part identity dedupe** for GME, FIZZ and CORT is left to D2 (see §2).
- **IN-RUN ISSUE REPORTING** (`ops.sp_report_run_issue`) was unreachable. Findings are in §6.

## 5. Metered calls owed to `ops.web_calls`

| Leg | Provider | Calls | Notes |
|---|---|---|---|
| Developments + held news (sub-agent) | parallel | 11 `web_search`, all ok | 2 Iran, 1 funding, 2 cross-asset/macro, 2 trade/deals, 2 earnings/PDUFA, 1 commentary, 1 held positions |
| Single-name event ID (sub-agent) | parallel | 16 `web_search`, all ok | 2 mover lists, plus per-name batches of up to 5 queries |
| Breadth | parallel | 1 `web_fetch` (3 URLs) | Barchart `$S5TH` ok, ChartRow ok, MacroMicro HTTP 403 |
| Sector driver (Brent) | fmp | 1 `commodities-historical-price-eod-light` BZUSD 12-08..12-12 | |
| HF capability check | hf | 1 `hf_fs` call: `search hf://papers` (long-context battery) + `ls hf://papers/daily/latest` | The daily listing was empty (Sunday): NO CAPTURE |
| Discovery, EDGAR, earnings calendar | none | 0 | Key-less curl only, so no row is owed |

The per-call query strings are in the run's scratch files, which are ephemeral. This table is the durable tally.

## 6. Unfiled findings (`ops.alerts` unreachable; RUNBOOK §26 step 4, OPS0 intake) — FILED 2026-12-15

- **Owner D1 (spec): DEGRADED MODE leaves the paper-book FUTILITY STOP undefined when its query is unreadable, as
  opposed to failed.** The plan says "if the query fails, record that and run the steps". With BigQuery down, the
  steps' only outputs are deferred writes into a book whose last recorded readiness already meets the 2026-12-12
  COST STOP. This run skipped the steps on that inference (§3). The spec could say so explicitly. Info.
- **Owner D1 (screen tooling): SEC EDGAR rate-limited the parallel submissions batch.** 52 of 182 symbols failed
  on the first pass at a parallelism of 6 and succeeded on a paced re-fetch (8 per second). Pace the batch from
  the start. Info.
- **Owner D2 (on re-auth): verify the ARQT and MTRN convergence targets** against their 12-11 closes (32.15 and
  203.43). Either may have crossed while the targets were unreadable (§4). Warning.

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
