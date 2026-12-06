2026-W49

# Weekly Post-Event Screen — Strategy B (W2)

**Run date:** 2026-12-06 (Sunday) · **Routine:** W2, deep research · **Marker:** 2026-W49
**Intake watermark:** 2026-11-22T08:17:26Z, this routine's own prior completion (`state.routine_catchup_window`). **Catch-up window: 13.99 days** — W2 did not run on 2026-11-29 (`period_missed` alert, 12-01) — so `CATCHUP[window_days=13.99]` is carried in the run note. W2 owes no missed-period body subsection: the 2026-W48 intake is wholly contained in this one, because the watermark did not advance.
**Durable record:** `events.decision_log` `cd8a9a6e-6f53-428e-9f5e-e3c779092d5e` (`entry_type='post-event-enrichment'`, strategy B) · zero `events.queue_events` items · zero `ops.alerts` rows filed.

**SCREEN MODE: INDEX (B router DO-NOT-ACTIVATE as of 2026-11-22).** AR_orc resolved `div-B-202611-3` on 11-22 (verdict `be6252e3`, row `ff38fcce`). This clears W47's held `PENDING` value and leaves the class unchanged.

**What decides this cycle:**
- **The fleet has been dark since 2026-11-25.** The IBKR connector was refused its sign-in at D1/D2a pre-flight, and D2, D3 and SL3 halted behind them. The open `connector_reauth_needed` and critical `connector` alerts (11-25) still stand, and `missed_run` fired again on 12-04. **D1 has written no screen row for the sessions 11-25, 11-27, 11-30, 12-01, 12-02, 12-03 or 12-04.** Any qualifying event on those seven sessions is invisible to this file, and PART 1 forbids W2 from covering the gap with its own pulls. W1 recorded the same gap this morning (`routine_run_warning`, 07:51Z). The open alerts already name the remedy, an owner re-authorization of the IBKR connector, so W2 files nothing further.
- **The intake that does exist is nearly spent.** 20 identities are eligible. 11 windows close **12-07** (1 session left) and 9 close **12-08** (2 left). Under DO-NOT-ACTIVATE, none can reach an entry unless a flip path writes ACTIVATE by then, and D2, the routine that would carry three of the four flip paths, is itself halted.

---

## SCOPE OF THIS RUN — WHAT W2 DOES AND DOES NOT DO

`SCREEN MODE: INDEX (B router DO-NOT-ACTIVATE as of 2026-11-22)`

W2 performs **zero market-wide discovery**:
- It pulled no broad bars, enumerated no movers and repeated no event search.
- It did not re-judge D1's §19 significance verdicts or D1's eligibility calls.
- **It pulled no price bars or quotes of any kind.** `scripts/check_routine_scope.py` enforces that boundary.
- The intake is the durable D1 `research-screen` / `single-name-move` record since W2's own last completion.

**METERED SPEND: ZERO.** No Parallel, web_search, web_fetch, FMP or HF call by the orchestrator or ANY sub-agent — every fact came from BigQuery, the IBKR connector, or repo files, all free. Consequently no ops.web_calls rows are owed or written — an honest zero, not an omission. (Index mode skips per-candidate enrichment. Two Sonnet data-assembly sub-agents did BigQuery reads and local `Watchlist.md` reads only. The IBKR connector itself was not called.)

**Router gate, read FIRST per the 2026-08-24 limb.** `state.current_regime`, scope `STRATEGY_ACTIVATION`, key `B`:

| Field | Value |
|---|---|
| value | `DO-NOT-ACTIVATE` |
| as_of | 2026-11-22 |
| event | `ff38fcce-2ea5-45cf-be9c-b0124b404e82` (event_ts 2026-11-23T00:42Z) |
| divergence | `div-B-202611-3`, resolved by AR_orc verdict cycle 1 (`be6252e3`), theater check DIVERGENT |
| Strategy A | `DO-NOT-ACTIVATE` (11-04, `066f367a`); zero open A positions |

**Coverage by D1 session** (the record W2 reads):

| Session | D1 `single-name-move` row |
|---|---|
| 11-20 (Fri) | `182dc13e` (written 11-22 by D1's Sunday scan) |
| 11-23 | `e7d9089e` |
| 11-24 | `f6c8cd43` |
| 11-25, 11-27, 11-30, 12-01, 12-02, 12-03, 12-04 | **MISSING — fleet blackout.** The 11-26 D1 `ops.run_log` `completed` row is a self-heal marker backfill from a git commit (`b6b6d446`), not a screen. |

---

## WINDOW ARITHMETIC

INCLUSIVE convention: session 1 = first trading session on/after the qualifying event date; window closes on the 10th session. Trading days from `state.market_calendar`: 11-26 is a holiday; 11-27 is a (listed) trading day; next session is 12-07.

| qed | Window closes | Sessions left from 12-07 inclusive | Identities |
|---|---|---|---|
| 2026-11-19 | 2026-12-03 | expired | 2 (INTU, GAP) |
| 2026-11-20 | 2026-12-04 | expired | 2 (BJ, BKE) |
| 2026-11-23 | 2026-12-07 | 1 | 11 eligible |
| 2026-11-24 | 2026-12-08 | 2 | 9 eligible |

**D2 window-close agreement: 24 of 24** (Watchlist.md index rows lines 2017-2040 state the same inclusive closes: 12-03, 12-04, 12-07, 12-08). The `qualifying_event_date` of an after-close item is the release date; the move is measured on the next session (`reaction_session`).

---

# PART 1 — D1-ORIGINATED POST-EVENT INTAKE (no market-wide re-screen)

## Intake source

Three `single-name-move` rows have landed since the watermark; none is superseded (`superseded_by` NULL); no D1 `superseded` correction exists for any intake row (the only two since 2026-10-20 are `c8a50e56` and `dc9251ab`, both older and not intake). Together they carry **24** `passed[]` items = 24 distinct ticker + qed identities. All 24 have `below_spec_floor=false`, `legacy_rule_pass=true` (min |move| 5.3544%), and both closes recorded.

| Decision id | Session screened | `passed[]` | Note |
|---|---|---|---|
| `182dc13e-a47e-4adb-8007-bb22b17bf553` | 2026-11-20 (Fri; Sunday scan 11-22) | 4 | router-gated; `degraded_legs` list present |
| `e7d9089e-6d87-4342-9a0c-8f8224ce930c` | 2026-11-23 | 4 | router-gated; 2 rejected_notable (ZS, EROK all-stock targets) |
| `f6c8cd43-9ffe-414c-bd1c-4d7b220c92c0` | 2026-11-24 | 16 | router-gated; closes re-measured from chart endpoint 16:00 ET (quote/info closing field carried after-hours prints); 4 rejected_notable |

- **Unanchored passed items:** none (all 24 carry a real qed and reaction_session). The unanchored names (NVDA/GPN in `182dc13e`, AMBA in `f6c8cd43`) sit only in `ANCHOR_UNRESOLVED` rejected tuples, not `passed`.
- **Deal-pinned rail:** no passed item's reason begins `deal-pinned:` or records a signed all-cash pinned deal. INSM (`f6c8cd43`) is `rejected_notable` DEAL_PINNED (Sanofi $175 cash) and ZS/EROK (`e7d9089e`) are STOCK_DEAL_TARGET rejected_notable; none is ranked or indexed. SNY is the ACQUIRER side of the INSM deal and CRWD the acquirer of ZS; both stay rankable (as HWC/PANW did in W47).
- **Non-intake rows by id:** sector-move `891ae9f6` (11-22), `75bbbe7c` (11-23), `0af1d48c` (11-24); add-candidate-review `df1aff29`, `c3c0ebcc`, `9611b651`; router `be6252e3` (div-B-202611-3 verdict, B DO-NOT-ACTIVATE); D2 research-deferral-checkpoints `aef9191c` (NRIX), `09c9e42e` (ANDE), `cab361f7` (RVMD), all HOLD.
- **D1 candidate/action records relevant to B:** none beyond the above; no B thesis/entry decision exists for any intake identity.

## Four-part identity dedupe (matched on FIELDS)

- **Queue rows:** no B `thesis-construction` row, open or terminal, carries any of the 24 ticker + qed identities. Same-ticker rows are distinct earlier events (payload `qualifying_event_date`): `thesis-BBIO-B-20261029` (qed 2026-10-29, DECLINE window lapsed), `thesis-RCUS-B-20261104` (qed 11-04, NO-ACTION), `thesis-TEX-B-20261028` (qed 10-28, DECLINE window lapsed). A later distinct event remains eligible.
- **Decision rows:** no B decision references an intake identity.
- **Open Strategy A positions:** none (`state.current_positions`: 14 B, 12 D rows).
- **Expired windows: 4 excluded:** INTU (qed 11-19, closed 12-03), GAP (11-19, 12-03), BJ (11-20, 12-04), BKE (11-20, 12-04).
- **Deal-pinned/passed exclusions:** 0.

**Excluded before enrichment: 4. Rankable: 20 (15 ranked at the cap, 5 below-cap).**

## RECORDED-FIGURE ARITHMETIC CHECK - 24 of 24, zero mismatches
`metric_pct` equals `(event_close/prior_close - 1) x 100` to 4 decimals for every item. No `rescreen-` item owed.

## CROSS-ROW CLOSE-CHAIN CHECK - 2 actionable-side hits, 0 defects
Scope: all 24 `single-name-move` rows since 2026-10-20 (passed, rejected_notable, 5,490 records including rejected_compact tuples; tuple date = its row session). Match on same name + same qed.
- **Actionable side (intake prior_close == other record's event_close):**
  - SMTC (qed 11-23, `f6c8cd43`): prior 104.13 == `e7d9089e` NO_IDENTIFIED_EVENT tuple session 11-23. Release after-close 21:15Z -> legitimate.
  - SYM (qed 11-23, `f6c8cd43`): prior 34.97 == `e7d9089e` NO_IDENTIFIED_EVENT tuple session 11-23. Release after-close 21:02Z -> legitimate.
- **Other side (not actionable):** NVDA, KYMR, RCUS (`e7d9089e` intake) run forward into `f6c8cd43` rejected_notable CHAIN_CARRY_FORWARD tuples (same qed 11-23).
- **Adjacent-date matches, not a hit under the same-qed rule (informational):** ADI (tuple 11-23, pre-open 11-24 release: normal prior-session chain), CRWD (tuple 11-20, pre-open 11-23 release), MMED (prior 16.71 equals a `d564cda0` ANCHOR_UNRESOLVED tuple event_close from ~11-06; 12 sessions apart, coincidence).
- A clean pass is not a clearance (tuple closes are discovery closes). No `rescreen-` item owed.

## MEASUREMENT OF RECORD
D2 index rows exist for all 24 identities (Watchlist.md lines 2017-2040); every one states its figures are D1's and "not re-measured by D2". D1 and D2 agree on figure, qed and window close for all 24. No D2 re-measured figure and no D1 superseded row, so the rank key is the D1 figure (arithmetically consistent, not broker-verified); `d1_figure` equals the published move for every row.

## Items preserved / ranked (cap 15)

| Rank | Tier (e) | Ticker | qed | Move % | Measured on | Window close | Sessions left from 12-07 | D1 id | Event |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `top-5` | NVDA | 2026-11-23 | +31.4825 | 2026-11-23 | 2026-12-07 | 1 | `e7d9089e` | Board reinstated Jensen Huang as President/CEO (press release 11-23 08:55 ET, 8-K 5.02), reversing the 11-12 resignation; pre-open |
| 2 | `top-5` | KYMR | 2026-11-23 | +30.4050 | 2026-11-23 | 2026-12-07 | 1 | `e7d9089e` | Positive BROADEN2 Phase 2b data for oral STAT6 degrader KT-621 in atopic dermatitis (8-K 7.01/8.01); pre-open |
| 3 | `top-5` | AMTM | 2026-11-23 | +20.0969 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | Q4/FY26 results (8-K Item 2.02 accepted 21:39Z); after-close release, first pricing session 11-24 |
| 4 | `top-5` | ANF | 2026-11-24 | +19.6867 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results (8-K Item 2.02 12:36Z); pre-open release |
| 5 | `top-5` | KSS | 2026-11-24 | +19.4811 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results and raised FY26 earnings guidance (8-K 2.02/7.01/8.01); pre-open release |
| 6 | `rest` | DY | 2026-11-24 | -18.0245 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | FQ3 results and Q4 outlook (8-K Item 2.02 12:03Z); pre-open release |
| 7 | `rest` | ADI | 2026-11-24 | -17.3729 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | FQ4 results and FQ1 guide (8-K Item 2.02 12:03Z); pre-open release |
| 8 | `rest` | SMTC | 2026-11-23 | -16.9692 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | FQ3 results (8-K 2.02/7.01 accepted 21:15Z); after-close release, first pricing session 11-24 |
| 9 | `rest` | HPE | 2026-11-23 | -16.3057 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | FQ4 results and outlook (8-K 2.02/7.01 accepted 21:12Z); after-close release, first pricing session 11-24 |
| 10 | `rest` | DKS | 2026-11-24 | +14.5882 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results (8-K 2.02/8.01 12:02Z); pre-open release |
| 11 | `rest` | MMED | 2026-11-24 | +14.1233 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | MiniMed Group FQ2 FY27 results (8-K 2.02/7.01 12:54Z); pre-open release |
| 12 | `rest` | DLTR | 2026-11-24 | +11.1790 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results (8-K 2.02/7.01 11:30Z); pre-open release |
| 13 | `rest` | SNY | 2026-11-24 | +10.9686 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Acquirer in the all-cash Insmed merger (Insmed 8-K 1.01 11:04Z; Sanofi 6-K 12:56Z); pre-open; acquirer side, not deal-pinned; D1 conviction 45 |
| 14 | `rest` | CRWD | 2026-11-23 | -8.9217 | 2026-11-23 | 2026-12-07 | 1 | `e7d9089e` | Q3 FY27 results plus definitive all-stock agreement to acquire Zscaler (~$43.9B; 8-K 2.02/1.01); pre-open; acquirer |
| 15 | `rest` | BBIO | 2026-11-23 | +8.5176 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | FDA approval of BBP-418 (Welgemda) for LGMD2I/R9 (8-K 8.01 accepted 21:49Z); after-close, first pricing session 11-24 |

Rank 15 (BBIO +8.5176) vs rank 16 (CENTA -7.8584): no tie at the cap.

### BELOW THE CAP (5 eligible, `below-cap`, not ranked)

CENTA -7.8584 (qed 11-23, `f6c8cd43`, window 2026-12-07, 1 left); TEX +7.2621 (qed 11-24, `f6c8cd43`, window 2026-12-08, 2 left); CENT -7.1573 (qed 11-23, `f6c8cd43`, window 2026-12-07, 1 left); SYM +6.9202 (qed 11-23, `f6c8cd43`, window 2026-12-07, 1 left); RCUS +5.5058 (qed 11-23, `e7d9089e`, window 2026-12-07, 1 left)

### EXCLUDED before enrichment (4, window expired)

| Ticker | qed | Move % | Window closed | D1 id |
|---|---|---|---|---|
| INTU | 2026-11-19 | -12.7669 | 2026-12-03 | `182dc13e` |
| GAP | 2026-11-19 | +11.4423 | 2026-12-03 | `182dc13e` |
| BJ | 2026-11-20 | -5.3544 | 2026-12-04 | `182dc13e` |
| BKE | 2026-11-20 | +5.6726 | 2026-12-04 | `182dc13e` |

### Unanchored passed items: none.

---

## POST-EVENT TRAJECTORY — re-sourced from D2's `CLOSED-WINDOW COHORT NOTE` series

**Definition.**
- **Source of record:** D2's `CLOSED-WINDOW COHORT NOTE` series in `Watchlist.md`. This cycle reads the three notes dated 11-22, 11-23 and 11-24 (lines 2125, 2127, 2129), all on or after W2's previous completed run date (2026-11-22). D2 has written no note after 11-24. W2 did not run 2026-11-29.
- **Dedupe:** on ticker + `qualifying_event_date`, against every identity published in the 2026-W47 per-ticker series. That leaves **30 new rows, with 0 overlaps and 0 internal duplicates.**
- **`gap_intact_pct`** follows the 2026-W38 definition: (window-close close − pre-event close) ÷ (event-session close − pre-event close) × 100.
- **Basis:** every annotation prints all three closes, so every row is **`basis: closes`**. The `m_d` formula was run as a cross-check and agrees within rounding (largest gap 0.19 points). None is UNMEASURED. Each note's `m` and `d` also reproduce from the printed closes.
- **Grouping:** each of the three notes calls its ten names one shared event-week cohort, "not ten independent draws". The 11-22 note has sub-cohorts by anchor (SSD, PII, NUE: event 10-26, closing 11-06; seven names: event 10-27, closing 11-09). The 11-23 and 11-24 notes are the third and fourth cohorts from the single 10-27 event tape (the 11-22 note drew seven names from it). So these are **three cohorts of correlated observations, not 30 independent ones.**
- Event-session close for after-close prints (FFIV, LSTR, ICLR, ENPH, LPLA, CSGP, LOGI) is the 10-28 reaction-session close; the qed stays 10-27. SSD, PII, NUE are 10-26 after-close prints measured on 10-27.

**This is a FIXED-HORIZON series.** One observation per identity, taken at that identity's own window close. It is not a continuation of, and must not be spliced onto, the retired 2026-W29..W38 COMMON-DATE cross-section.

### Aggregate, offered only beside the per-ticker rows that follow

| Statistic | Value |
|---|---|
| New observations | 30 |
| Median `gap_intact_pct` | 90.05 |
| ≥ 100 (move fully intact or extended) | 15 |
| < 0 (move fully reversed and beyond) | 6: NUE, GLXY, EEFT, AWI, JCI, TRU |
| Median per note (11-22 / 11-23 / 11-24) | 146.26 / 60.00 / 72.70 |
| D2's own summaries (continuations to reversals, median drift) | 11-22 7:3, +7.01%; 11-23 5:5, +2.81%; 11-24 3:7, +7.86% |
| UNMEASURED | 0 |

These three cohorts all sit on the 10-26/10-27 event tape and two of them are drawn from the same single day. That is a record and not a trend, and no criterion is re-derived from it. For context only: the W47 file's five cohorts had per-note medians 174.87 / 151.98 / 125.29 / 72.27 / -21.22.

### Per-ticker series (30 new annotations, in D2 note order)

| # | Ticker | qed | Window close | m % | d % | Pre-event close | Event close | Window-close close | `gap_intact_pct` | Basis | D2 reading | Grouping | D2 note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SSD | 2026-10-26 | 2026-11-06 | +5.31 | +2.7288 | 181.99 | 191.66 | 196.89 | 154.08 | `closes` | CONTINUATION but small | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 2 | PII | 2026-10-26 | 2026-11-06 | +5.28 | +8.6290 | 55.15 | 58.06 | 63.07 | 272.16 | `closes` | CONTINUATION | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 3 | NUE | 2026-10-26 | 2026-11-06 | +5.22 | -9.5351 | 257.35 | 270.79 | 244.97 | -92.11 | `closes` | REVERSAL | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 4 | HRI | 2026-10-27 | 2026-11-09 | +22.76 | +7.1255 | 127.13 | 156.06 | 167.18 | 138.44 | `closes` | CONTINUATION | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 5 | KNSA | 2026-10-27 | 2026-11-09 | +22.23 | +10.7175 | 72.98 | 89.2 | 98.76 | 158.94 | `closes` | CONTINUATION | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 6 | XYL | 2026-10-27 | 2026-11-09 | -14.21 | +6.8921 | 108.24 | 92.86 | 99.26 | 58.39 | `closes` | REVERSAL | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 7 | SOFI | 2026-10-27 | 2026-11-09 | +13.42 | +2.1341 | 14.46 | 16.4 | 16.75 | 118.04 | `closes` | CONTINUATION but small | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 8 | PNR | 2026-10-27 | 2026-11-09 | +12.80 | +12.6987 | 55.22 | 62.29 | 70.2 | 211.88 | `closes` | CONTINUATION | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 9 | ABG | 2026-10-27 | 2026-11-09 | +12.74 | +7.8107 | 172.96 | 194.99 | 210.22 | 169.13 | `closes` | CONTINUATION | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 10 | BA | 2026-10-27 | 2026-11-09 | -10.69 | +2.4973 | 188.31 | 168.18 | 172.38 | 79.14 | `closes` | REVERSAL but small | cohort A (11-22, 10-26/10-27 week) | 2026-11-22 |
| 11 | GLXY | 2026-10-27 | 2026-11-09 | +9.57 | -15.5413 | 15.68 | 17.18 | 14.51 | -78.00 | `closes` | REVERSAL | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 12 | LECO | 2026-10-27 | 2026-11-09 | +9.17 | +0.7331 | 258.65 | 282.37 | 284.44 | 108.73 | `closes` | CONTINUATION but small | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 13 | AIT | 2026-10-27 | 2026-11-09 | -8.35 | -0.0874 | 324.68 | 297.58 | 297.32 | 100.96 | `closes` | CONTINUATION but flat | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 14 | GWRE | 2026-10-27 | 2026-11-09 | -8.05 | -4.9128 | 183.96 | 169.15 | 160.84 | 156.11 | `closes` | CONTINUATION | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 15 | ITRI | 2026-10-27 | 2026-11-09 | +7.77 | +5.7324 | 87.73 | 94.55 | 99.97 | 179.47 | `closes` | CONTINUATION | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 16 | EEFT | 2026-10-27 | 2026-11-09 | -7.72 | +20.1830 | 63.95 | 59.01 | 70.92 | -141.09 | `closes` | REVERSAL | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 17 | AWI | 2026-10-27 | 2026-11-09 | -5.74 | +15.2935 | 164.82 | 155.36 | 179.12 | -151.16 | `closes` | REVERSAL | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 18 | HSBC | 2026-10-27 | 2026-11-09 | -5.70 | +4.8948 | 91.21 | 86.01 | 90.22 | 19.04 | `closes` | REVERSAL | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 19 | JCI | 2026-10-27 | 2026-11-09 | +5.68 | -9.2315 | 147.5 | 155.88 | 141.49 | -71.72 | `closes` | REVERSAL | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 20 | GM | 2026-10-27 | 2026-11-09 | +5.54 | +11.3111 | 76.31 | 80.54 | 89.65 | 315.37 | `closes` | CONTINUATION | cohort B (11-23, 10-27 day) | 2026-11-23 |
| 21 | HUBB | 2026-10-27 | 2026-11-09 | -5.47 | +1.6786 | 459.4 | 434.28 | 441.57 | 70.98 | `closes` | REVERSAL but small | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 22 | RCL | 2026-10-27 | 2026-11-09 | +5.46 | +13.8754 | 280.6 | 295.92 | 336.98 | 368.02 | `closes` | CONTINUATION | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 23 | TRU | 2026-10-27 | 2026-11-09 | -5.28 | +10.1962 | 79.62 | 75.42 | 83.11 | -83.10 | `closes` | REVERSAL | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 24 | FFIV | 2026-10-27 | 2026-11-09 | -20.43 | -13.0714 | 459.36 | 365.53 | 317.75 | 150.92 | `closes` | CONTINUATION | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 25 | LSTR | 2026-10-27 | 2026-11-09 | -17.76 | +5.5259 | 168.78 | 138.8 | 146.47 | 74.42 | `closes` | REVERSAL | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 26 | ICLR | 2026-10-27 | 2026-11-09 | +17.04 | -3.0678 | 182.98 | 214.16 | 207.59 | 78.93 | `closes` | REVERSAL | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 27 | ENPH | 2026-10-27 | 2026-11-09 | -16.03 | +16.3665 | 29.76 | 24.99 | 29.08 | 14.26 | `closes` | REVERSAL | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 28 | LPLA | 2026-10-27 | 2026-11-09 | -15.23 | +13.4849 | 317.56 | 269.19 | 305.49 | 24.95 | `closes` | REVERSAL | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 29 | CSGP | 2026-10-27 | 2026-11-09 | -13.96 | +13.4350 | 32.01 | 27.54 | 31.24 | 17.23 | `closes` | REVERSAL | cohort C (11-24, 10-27 day) | 2026-11-24 |
| 30 | LOGI | 2026-10-27 | 2026-11-09 | -12.12 | -0.7327 | 111.82 | 98.27 | 97.55 | 105.31 | `closes` | CONTINUATION but flat | cohort C (11-24, 10-27 day) | 2026-11-24 |

Grouping key: all three are shared-catalyst cohorts as D2 states them; none is an independent observation.

### Not yet in the series — PENDING D2 ANNOTATION, and the named GAPs

- **PENDING D2 ANNOTATION, as D2's most recent note (11-24) states it, not re-derived:** "Remaining backlog: 557 unannotated closed rows … (8 closing 2026-11-09, ZWS first; 64 closing 2026-11-10; 80 closing 2026-11-11; 16 closing 2026-11-12; 26 closing 2026-11-13; 82 closing 2026-11-16; 133 closing 2026-11-17; 96 closing 2026-11-18; 20 closing 2026-11-19; 27 closing 2026-11-20; 3 closing 2026-11-23; 2 closing 2026-11-24); the next oldest window-close date is 2026-11-09 (ZWS)."
  - The note predates later closes, which add more pending windows. They are pending, not gaps and not zeros. D2 writes ten a run, so at that pace the backlog takes roughly 56 runs to clear. That is D2's lane, not W2's.
  - D2's added rows carry later closes (INTU, GAP 12-03; BJ, BKE 12-04; NVDA, KYMR, CRWD, RCUS and the 11-23 events 12-07; the 11-24 events 12-08). They are not closed and not counted.
- **Named GAPs (intake identity with no index row at all):** none new. All 24 intake identities this cycle have a D2 index row (Watchlist.md lines 2017–2040). Earlier GAPs unchanged: EFXT, CRWV 10-14, BULL, SPOT 10-07, ARGX and ECHO.

### Repeat names
- None of the 30 new tickers appears in the W47 series or in this cycle's 24-identity intake.

### What W2 adds from its own durable record: the GRADING OUTCOME series, itemized per ticker

Latest status per item key (`events.queue_events`, B `thesis-construction`, enqueued since 11-09) is still **456 items, all `complete`**. **None was updated since 2026-11-22 and none was enqueued since 11-16**, so the W47 table (by `qualifying_event_date`: 10-28/10-29/10-30/11-02 all DECLINE lapsed; 11-03 81; 11-04 133; 11-05 55; 11-09 1) and W46's top-5 outcomes (IRTC GO, KRMN, FROG, TMDX, FRVO NO-GO criterion-2) are unchanged. No new graded identity, no new staging.

Changes on the B lane since 11-22, none of them thesis-construction items:
- **Router:** `div-B-202611-3` (divergence-review) completed 2026-11-22: AR_orc verdict **DO-NOT-ACTIVATE** (DIVERGENT, judge_independent=TRUE), STRATEGY_ACTIVATION bound, hold cleared.
- **Three research-deferral checkpoints** (W4 2026-W47, originating from W3, not W2 identities) drained by D2 on their 2026-11-23 due date, each **HOLD, no order**: ANDE (decision `09c9e42e`), NRIX (`aef9191c`), RVMD (`cab361f7`).
- The 14 `entry-*-B-20261115` ORDER_STAGED items (ANDE, ARQT, SYY, ECG, EXPE, IRTC, MCY, MTRN, NRIX, DDOG, RELY, ROK, RVMD, SM) are all `filled`, with no status change since 11-16. The W47 file itemized only IRTC from this set, so no position-level table is added.

---

## COHORT-WIDE STRUCTURAL FINDINGS ON THE NEW ROWS — record-read only

**S-T1 — continuation vs reversal by sign.** Of 30 new rows, 15 are at or above 100 and 6 are below 0. By event direction: 15 up-moves (11 intact or extended) and 15 down-moves (4 intact or extended). The 6 full-reversal rows are NUE, GLXY, JCI (up-moves) and EEFT, AWI, TRU (down-moves).
**S-T2 — dependence.** All 30 share the 10-26/10-27 event tape; 27 of them one calendar day (10-27) and one 11-09 window close. Per-note medians (146.26 / 60.00 / 72.70) and D2's own tallies (7:3, 5:5, 3:7) change with the cohort. Combined with the W47 five cohorts, the sign still changes cohort to cohort, so no base rate is claimed and no criterion re-derived.
**S-T3 — common window dates.** Per D2, six of the 11-24 cohort printed their window-high close on 11-03 or 11-04 and three their window-low close on 11-05 or 11-06; GLXY, AIT, GWRE and JCI each printed an 11-05 low. D2 did not measure the broad tape and none is claimed.
**S-T4 — grading dependence.** None of the 30 identities has a B `thesis-construction` item, order, GO/NO-GO or position, so all 30 expired ungraded. Their qeds (10-26/10-27) predate the earliest qed in the 11-09 ACTIVATE drain (10-28), and W2 does not attribute a cause beyond that record.
**S-T5 — anchor and measurement quality.** All 30 notes' prior and event closes were reproduced by D2 against the index rows on the expected bar dates, and `m`, `d` recomputed here from the printed closes match to the printed precision. No deal-pinned names among the 30 (D2). Ten of the 30 are after-close prints measured on the next session (SSD, PII, NUE, FFIV, LSTR, ICLR, ENPH, LPLA, CSGP, LOGI).

---

---

# PART 2 — RANKED SHORTLIST (INDEX MODE)

INDEX MODE fields per row: (a) ticker, (b) `qualifying_event_date`, (c) event-day close-to-close move (D1 figure; D2 re-measured none), (d) window close, (e) originating D1 decision id, (f) one-line factual event description from D1's own record, (g) rank, (h) tier. **Tier is set strictly by rank (TIER PIN):** ranks 1–5 are `top-5` and ranks 6–15 are `rest`. The tables and headings around the rows are presentation only. The mispricing direction and magnitude, retrieved comparables, information-versus-sentiment and convergence indicators are **not assessed (INDEX MODE)**.

| Rank | Tier (e) | Ticker | qed | Move % | Measured on | Window close | Sessions left from 12-07 | D1 id | Event |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `top-5` | NVDA | 2026-11-23 | +31.4825 | 2026-11-23 | 2026-12-07 | 1 | `e7d9089e` | Board reinstated Jensen Huang as President/CEO (press release 11-23 08:55 ET, 8-K 5.02), reversing the 11-12 resignation; pre-open |
| 2 | `top-5` | KYMR | 2026-11-23 | +30.4050 | 2026-11-23 | 2026-12-07 | 1 | `e7d9089e` | Positive BROADEN2 Phase 2b data for oral STAT6 degrader KT-621 in atopic dermatitis (8-K 7.01/8.01); pre-open |
| 3 | `top-5` | AMTM | 2026-11-23 | +20.0969 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | Q4/FY26 results (8-K Item 2.02 accepted 21:39Z); after-close release, first pricing session 11-24 |
| 4 | `top-5` | ANF | 2026-11-24 | +19.6867 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results (8-K Item 2.02 12:36Z); pre-open release |
| 5 | `top-5` | KSS | 2026-11-24 | +19.4811 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results and raised FY26 earnings guidance (8-K 2.02/7.01/8.01); pre-open release |
| 6 | `rest` | DY | 2026-11-24 | -18.0245 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | FQ3 results and Q4 outlook (8-K Item 2.02 12:03Z); pre-open release |
| 7 | `rest` | ADI | 2026-11-24 | -17.3729 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | FQ4 results and FQ1 guide (8-K Item 2.02 12:03Z); pre-open release |
| 8 | `rest` | SMTC | 2026-11-23 | -16.9692 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | FQ3 results (8-K 2.02/7.01 accepted 21:15Z); after-close release, first pricing session 11-24 |
| 9 | `rest` | HPE | 2026-11-23 | -16.3057 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | FQ4 results and outlook (8-K 2.02/7.01 accepted 21:12Z); after-close release, first pricing session 11-24 |
| 10 | `rest` | DKS | 2026-11-24 | +14.5882 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results (8-K 2.02/8.01 12:02Z); pre-open release |
| 11 | `rest` | MMED | 2026-11-24 | +14.1233 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | MiniMed Group FQ2 FY27 results (8-K 2.02/7.01 12:54Z); pre-open release |
| 12 | `rest` | DLTR | 2026-11-24 | +11.1790 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Q3 results (8-K 2.02/7.01 11:30Z); pre-open release |
| 13 | `rest` | SNY | 2026-11-24 | +10.9686 | 2026-11-24 | 2026-12-08 | 2 | `f6c8cd43` | Acquirer in the all-cash Insmed merger (Insmed 8-K 1.01 11:04Z; Sanofi 6-K 12:56Z); pre-open; acquirer side, not deal-pinned; D1 conviction 45 |
| 14 | `rest` | CRWD | 2026-11-23 | -8.9217 | 2026-11-23 | 2026-12-07 | 1 | `e7d9089e` | Q3 FY27 results plus definitive all-stock agreement to acquire Zscaler (~$43.9B; 8-K 2.02/1.01); pre-open; acquirer |
| 15 | `rest` | BBIO | 2026-11-23 | +8.5176 | 2026-11-24 | 2026-12-07 | 1 | `f6c8cd43` | FDA approval of BBP-418 (Welgemda) for LGMD2I/R9 (8-K 8.01 accepted 21:49Z); after-close, first pricing session 11-24 |

**Below the cap (`below-cap`, not ranked):** CENTA, TEX, CENT, SYM, RCUS. Details are in PART 1.

## ROUTING

- **Router-gated, not rank-gated.** W4 §C routes the ranked rows to `Watchlist.md`'s "Strategy B watch overflow" section. W4's top tier is exactly the rows whose field (h) reads `top-5`: **NVDA, KYMR, AMTM, ANF, KSS**.
- No B `thesis-construction` enqueue is owed under DO-NOT-ACTIVATE.
- Every eligible window closes on 12-07 or 12-08. A flip would have to land, and D2 would have to run, inside those two sessions.

## FINDINGS — zero alerts filed, zero queue items

- **Arithmetic check:** 24 of 24 clean.
- **Close-chain check:** 2 actionable-side hits (SMTC and SYM). Both are after-close releases, which the rule treats as legitimate, so there are 0 defects and no `rescreen-` items.
- **Fleet blackout since 11-25:** out of W2's scope and already fully alerted (IBKR `connector_reauth_needed`, critical `connector`, recurring `missed_run`, `period_missed`, and W1's `routine_run_warning`). W2 adds no duplicate.
- **D2's CLOSED-WINDOW COHORT NOTE series has stalled at the 11-24 note** with a backlog of 557. That is the same blackout seen from D2's side, not a separate defect.

## HONEST LIMITS OF THIS RUN

- **Coverage is truncated at the 11-24 session.** Seven sessions are missing (see above). This file is therefore NOT a complete census of B-eligible events in the 2026-11-22..12-06 window.
- **Figures are not broker-verified.** Every ranked figure is D1's discovery figure. It passes the arithmetic check, but D2 has not re-measured it, and D2 is the step that owns re-measurement at thesis construction.
- **The trajectory rows are one event tape.** All 30 come from the 10-26/10-27 event tape, so they are three correlated cohorts, not 30 independent draws.
