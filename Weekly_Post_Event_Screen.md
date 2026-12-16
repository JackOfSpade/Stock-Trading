2026-W51

# Weekly Post-Event Screen — Strategy B (W2)

**Run date:** 2026-12-15 (Tue; America/Denver) · **Routine:** W2, deep research · **Marker:** 2026-W51
**Catch-up run.** This is the catch-up of miss key `W2|2026-12-13`, the Sunday slot in ISO week 2026-W50. BigQuery was de-authorized 2026-12-13..12-14, so the scheduled slot halted. The OPS2 catch-up executor hosted this run inline on 2026-12-16 UTC.
**Intake watermark:** 2026-12-06T08:17:56Z, this routine's own prior completion (`state.routine_catchup_window`). **Window: 9.83 days.** That is under the 10.5-day weekly threshold, so no `CATCHUP[...]` token is owed.
**Durable record:** `events.decision_log` `bc463888-4dfe-42d5-a826-885fdc51c8aa` (`entry_type='post-event-enrichment'`, strategy B). No `events.queue_events` items were written and no `ops.alerts` rows were filed.

**SCREEN MODE: INDEX (B router DO-NOT-ACTIVATE as of 2026-12-10).** D2's 12-10 measured-trigger review wrote this value (event `3ef3ac0e`).

**What decides this cycle:**
- **B was ACTIVATE for two days and then went back.**
  - M4 flipped B to ACTIVATE on 2026-12-08 (`dfd57dcf`, standing fundamental `0afaa5f8`). That same evening D2 graded the 21 B-floor identities from D1's FULL 12-08 screen: **3 GO (ALB, AZO, CYTK), 18 NO-GO.** All three GO entries filled on 12-09 (`8bb64737`).
  - On 2026-12-10, D2 measured `vix_regime_high` and `breadth_mom_drop_gt10` and wrote B back to DO-NOT-ACTIVATE under rail 1. That write superseded 19 D1 top-tier handoffs from 12-09 and 12-10 before any thesis was built on them.
  - Those 21 graded identities are excluded here by the four-part dedupe. The 19 superseded ones are not excluded: they are index-only and are ranked below.
- **The intake is large because it covers two weeks of D1 flow.** That flow includes D1's 12-06 gap catch-up of the six sessions lost to the November blackout. **104 passed items, 45 eligible, 15 ranked.**
- **Coverage is degraded at the tail.** The 12-11 and 12-14 D1 screens ran in degraded mode (BigQuery de-authed) and were landed late on 12-15. On the 12-15 session D1's EDGAR leg was refused with HTTP 403, so all 84 movers of ≥5% are `ANCHOR_UNRESOLVED` and none passed. Open alert `c140a310` already covers that, so W2 files nothing more.

---

## SCOPE OF THIS RUN — WHAT W2 DOES AND DOES NOT DO

`SCREEN MODE: INDEX (B router DO-NOT-ACTIVATE as of 2026-12-10)`

W2 performs **zero market-wide discovery**:
- It pulled no broad bars, enumerated no movers and repeated no event search.
- It did not re-judge D1's §19 significance verdicts or D1's eligibility calls.
- **It pulled no price bars or quotes of any kind.** `scripts/check_routine_scope.py` enforces that boundary.
- The intake is the durable D1 `research-screen` / `single-name-move` record since W2's own last completion.

**METERED SPEND: ZERO.** The orchestrator and every sub-agent made no Parallel, web_search, web_fetch, FMP or HF call. Every fact came from BigQuery or from repo files, all free, and no sub-agent was spawned. The IBKR connector was not called either. So no `ops.web_calls` rows are owed or written. That is a true zero, not a missing record. INDEX MODE skips the per-candidate enrichment that would otherwise use metered calls.

**Router gate, read FIRST per the 2026-08-24 limb.** `state.current_regime`, scope `STRATEGY_ACTIVATION`, key `B`:

| Field | Value |
|---|---|
| value | `DO-NOT-ACTIVATE` |
| as_of | 2026-12-10 |
| event | `3ef3ac0e-95d3-4c13-8a49-c6079c043c04` (event_ts 2026-12-10T23:23Z), source "D2 router-review" (review entry `ba248793`), divergence_id NULL |
| rationale (as stored) | D2 measured `vix_regime_high` (VIX 26.23) and `breadth_mom_drop_gt10`. Technical reads SPY_TREND NEUTRAL, so B's technical line is DO-NOT-ACTIVATE. The standing fundamental ACTIVATE (`0afaa5f8`, cycle 2026-12-06) was judged conditional, so rail 1 gives DO-NOT-ACTIVATE. D2's standing fundamental call that night: `2743770b` DO-NOT-ACTIVATE. |
| history since the prior run | M4 FLIP TO ACTIVATE 2026-12-08 (`dfd57dcf`). `div-B-202612-1` closed SUPERSEDED (`3917800b`). D2 rail-1 write back to DO-NOT-ACTIVATE 2026-12-10. |
| Strategy A | `DO-NOT-ACTIVATE` (11-04, `066f367a`). Zero open A positions (`state.current_positions`: 15 B, 12 D rows). |

**Coverage by D1 session** (the record W2 reads):

| Session(s) | D1 `single-name-move` row | Mode | `passed[]` |
|---|---|---|---|
| 11-25, 11-27, 11-30, 12-01, 12-02, 12-03 (gap catch-up) + 12-04 | `667f2f72` (written 12-06) | router-gated | 37 (`gap_sessions` counts 769 unitemized no-own-filing movers) |
| 12-07 | `fee2b581` | router-gated | 9 |
| 12-08 | `664c2839` | FULL (B ACTIVATE), incl. 5 gated-rechecks of 12-04/12-07 | 34 (21 B-floor, 13 `below_spec_floor`) |
| 12-09 | `6f1bc18e` (hosted late by OPS2, 12-10 ~05Z) | FULL | 15 |
| 12-10 | `7564f9c9` | FULL | 4 |
| 12-11 | `2bdf9551` (landed 12-15 from the degraded 12-13 run) | DEGRADED | 3 |
| 12-14 | `e2804cf2` (landed 12-15 from the degraded 12-14 run) | DEGRADED | 2 |
| 12-15 | `25ad3356` | router-gated | **0**: 84 `ANCHOR_UNRESOLVED` tuples after the EDGAR 403 (alert `c140a310`) |

### Missed period 2026-W50 (slot 2026-12-13): contained in this intake

The W50 slot would have read the same D1 rows from the same watermark through 12-13. The watermark never advanced, because no W2 run completed in between. So the W50 intake is a strict subset of this run's intake, and every W50 identity appears exactly once in PART 1 and PART 2 below. There is no separate W50 shortlist, and no backdated period write was made.

---

## WINDOW ARITHMETIC

INCLUSIVE convention: session 1 is the first trading session on or after the qualifying event date, and the window closes on the 10th session. Trading days come from `state.market_calendar`: 12-25 is a holiday and 12-24 is a session. **Sessions left are counted from 2026-12-16 inclusive**, because this run executes after the 12-15 close.

| qed | Window closes | Sessions left | Eligible identities |
|---|---|---|---|
| ≤ 2026-12-02 | ≤ 2026-12-15 | expired | 25 excluded |
| 2026-12-03 | 2026-12-16 | 1 | 11 |
| 2026-12-04 | 2026-12-17 | 2 | 4 |
| 2026-12-07 | 2026-12-18 | 3 | 6 |
| 2026-12-08 | 2026-12-21 | 4 | 5 |
| 2026-12-09 | 2026-12-22 | 5 | 11 |
| 2026-12-10 | 2026-12-23 | 6 | 5 |
| 2026-12-11 | 2026-12-24 | 7 | 1 |
| 2026-12-14 | 2026-12-28 | 8 | 2 |

**D2 window-close agreement: 45 of 45.** D2's new-entry index rows (Watchlist.md lines 2089-2158) state the same inclusive closes. For an after-close item, the `qualifying_event_date` is the release date and the move is measured on the next session (`reaction_session`).

---

# PART 1 — D1-ORIGINATED POST-EVENT INTAKE (no market-wide re-screen)

## Intake source

Seven `single-name-move` rows since the watermark carry `passed[]` items, and an eighth (`25ad3356`) carries none. None is superseded. No D1 `superseded` correction exists for any intake row. Together they carry **104 `passed[]` items**:
- 91 items are at or above B's spec floor.
- 13 are `below_spec_floor=true` and are context only: RVMD, LTH, AGCO, AVTR, SUNB, CPRT (12-07), CNM, COHR, ASO, ON, SWK, PODD and IT, all from `664c2839`.
- All 104 carry both closes.

| Decision id | Sessions | `passed[]` | Note |
|---|---|---|---|
| `667f2f72-ec43-489b-8ad2-363cdf1bb70a` | 11-25..12-04 | 37 | router-gated gap catch-up; LIND `rejected_notable` DEAL_PINNED (all-cash $41) |
| `fee2b581-8a21-4118-8547-93b24580e6fc` | 12-07 | 9 | router-gated |
| `664c2839-3325-49ec-a87f-c839cd7659e9` | 12-08 | 34 | FULL; all 21 B-floor items graded by D2 the same evening |
| `6f1bc18e-0877-4355-a653-2149fddc28ae` | 12-09 | 15 | FULL; MOD 12-08 `rejected_notable` DEAL_PINNED (Samsung $267.35 cash) |
| `7564f9c9-d2de-41dd-beb1-f661996ffcc4` | 12-10 | 4 | FULL |
| `2bdf9551-56d2-4e27-92ee-963e3fe56d75` | 12-11 | 3 | DEGRADED: D1 could not run the BigQuery dedupe or chain query, and did them by hand instead |
| `e2804cf2-e27b-4ebd-a04d-2ebb20dfc95a` | 12-14 | 2 | DEGRADED (same) |
| `25ad3356-1c7d-4cd6-b6b7-a1749129e197` | 12-15 | 0 | router-gated; every mover ANCHOR_UNRESOLVED (EDGAR 403) |

- **Unanchored passed items:** none. Every passed item carries a real qed and `reaction_session`. The 84 unanchored 12-15 names sit only in `rejected_compact.ANCHOR_UNRESOLVED`, not in `passed`.
- **Deal-pinned rail:** no passed item's reason begins `deal-pinned:` or records a signed all-cash pinned deal. LIND and MOD (12-08 event) are `rejected_notable` DEAL_PINNED, and neither is ranked or indexed. KNTK (part-stock target) and TSLA (talks ended) are not pinned.
- **Non-intake rows, by id:**
  - sector-move: `1932204c`, `c4b696f7`, `a12fd6f1`, `32912187`, `9ad46be3`, `52fb5134`, `570433c6`, `7c1587e6`
  - add-candidate-review: `392354da`, `95145b92`, `dff6fef8` (ARQT flagged and D2 then declined its add-tranche, `57043425`), `e3d0fe5c`, `39ec03c0`, `18f88d06`, `7f6bd84d`, `3709a238`
  - router: `0afaa5f8`, `dfd57dcf`, `3917800b`, `2743770b`
  - B exits: SYY and RELY closed 12-08; NRIX invalidation exit staged; IRTC and ARQT convergence exits staged 12-15
- **D1 candidate/action records relevant to B:** none beyond the above.

## Four-part identity dedupe (matched on FIELDS)

- **Queue rows:** no B `thesis-construction` row exists in `events.queue_events` since 2026-12-01, open or terminal. The 12-08 drain ran directly from D1's FULL-mode handoff, with keys such as `thesis-ALB-B-20261207` recorded inside the decision rows.
- **Decision rows:** **21 identities have a B `thesis-construction` decision** (D2, 2026-12-08), and all 21 are excluded:
  - **GO:** ALB 12-07 (`cde19332`), AZO 12-08 (`9e602599`), CYTK 12-08 (`4671f7c0`).
  - **NO-GO:** APP 12-08 (`1d6f9dcd`), CMCSA 12-08 (`26a7a3ea`), COGT 12-07 (`7799eb82`), FRHC 12-04 (`aa924a33`), IEP 12-04 (`5e261d29`), LYFT 12-08 (`52f924c8`), MANU 12-08 (`d9ead87b`), MOD 12-04 (`da624762`), OC 12-08 (`f307959a`), RBLX 12-07 (`13495d50`), SAIL 12-08 (`0f762f12`), SEZL 12-07 (`d0fc948f`), THO 12-08 (`29aca731`), TOL 12-07 (`95d49f50`), UNFI 12-08 (`265eb4e8`), VERA 12-07 (`54c8db03`), WFRD 12-08 (`ff33a825`), WLY 12-08 (`4a7488e9`).
  - No other intake identity has a decision row.
- **Distinct earlier events on repeat tickers remain eligible:**
  - NVDA 12-04 (W49 had NVDA 11-23).
  - SYM 12-09 (W49 below-cap SYM 11-23).
  - ORA 12-08 (ORA 12-02 is expired).
  - ORKA 12-14 (ORKA 10-26 is an old index row).
  - GMAB 12-04 (10-23 and 10-28 are old rows).
  - GWRE 12-03 (09-04 and 10-27 identities are already in the trajectory series).
- **Open Strategy A positions:** none.
- **Expired windows (closed on or before 12-15): 25 excluded**, all from `667f2f72`. Expiry is mechanical, not a re-judgment:
  - qed 11-24: NTNX, HPQ, URBN
  - qed 11-25: LI
  - qed 11-30: SMMT, RBRK, KNTK
  - qed 12-01: PCVX, MDB, HUT, GTLB, BOX, VSTS, NTAP, ASAN, CPRT, HQY
  - qed 12-02: NTSK, ARGX, M, LYCA, ARE, DCI, ORA, SNOW
- **Deal-pinned / passed exclusions:** 0.
- **Already in `Watchlist.md`'s watch overflow (written by D2 on 2026-12-10, not by W4):** 19 of the eligible identities (MBX ... SYM). This is a Watchlist row, not a queue or decision record, so it does not exclude them here. W4 should dedupe on ticker + qed when it routes.

**Excluded before enrichment: 46 (25 expired + 21 D2-graded); 13 more are context-only below the floor. Rankable: 45 (15 ranked at the cap, 30 below-cap).**

## RECORDED-FIGURE ARITHMETIC CHECK - 104 of 104, zero mismatches
`metric_pct` equals `(event_close/prior_close - 1) x 100` to 4 decimals for every passed item; the largest residual is 0.00005. No `rescreen-` item is owed.

## CROSS-ROW CLOSE-CHAIN CHECK - 3 actionable-side hits, 0 defects
Scope: every `single-name-move` row since 2026-11-20 that is not superseded. That covers 2,244 records: `passed`, `rejected_notable`, `rejected_compact` tuples and the 12-06 row's `gap_rejected_compact` tuples. A tuple's date is its own session field, or failing that its row's `target_session`. Matches are on the same name and the same qed.
- **Actionable side (the intake item's `prior_close` equals another record's `event_close`):**
  - NVDA (qed 12-04, `fee2b581`): prior 138.81 equals `667f2f72`'s 12-04 NO_OWN_EVENT tuple. The NT 10-Q came after the close (21:45Z), so this is legitimate.
  - XE (qed 12-04, `fee2b581`): prior 8.53 equals `667f2f72`'s 12-04 NO_OWN_EVENT tuple. The release came after the close (21:35Z), so this is legitimate.
  - SEZL (qed 12-07, `664c2839`, already D2-graded): prior 159.27 equals `fee2b581`'s 12-07 ANCHOR_UNRESOLVED tuple. The 13D/A came after the close (23:10Z), so this is legitimate.
- **Other side (not actionable):** MOD 12-04, SAIL 12-08 and WLY 12-08 chain forward into later `rejected_notable` OWN_EVENT_PRIOR_SESSION records. D1's own `cross_row_chain_check` text already records all three.
- A clean pass is not a clearance, because tuple closes are discovery closes. No `rescreen-` item is owed.

## MEASUREMENT OF RECORD
D2 index rows exist for all 45 eligible identities (Watchlist.md lines 2089-2158). Every one states that its figures are D1's and "not re-measured by D2". There is no D2 re-measured figure and no D1 `superseded` row, so the rank key is the D1 figure. That figure is arithmetically consistent but not broker-verified, and `d1_figure` equals the published move on every row. (The 21 D2-graded identities do carry `remeasured_move_pct`, and each matches D1 to 4 decimals, but those identities are excluded.)

**Anchor observation, HRL only (below-cap, so it changes no routing):** D1 recorded qed 2026-12-03 with reaction session 12-03 and noted that the release was "dated 12-03". The 8-K, however, was accepted 2026-12-02 at 22:43Z, after the close. If the acceptance time governs the anchor, the qed is 12-02 and the window closed on 12-15. W2 keeps D1's qed as recorded. The anchor belongs to D1/D2, and W2 files nothing.

## Items preserved / ranked (cap 15)

| Rank | Tier (e) | Ticker | qed | Move % | Measured on | Window close | Sessions left from 12-16 | D1 id | Event |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `top-5` | MBX | 2026-12-09 | +64.0743 | 2026-12-09 | 2026-12-22 | 5 | `6f1bc18e` | Positive Phase 1 data for once-monthly GLP-1/GIP MBX 4291; $400M offering after the close; pre-open 07:00 ET · already in watch overflow (D2 12-10) |
| 2 | `top-5` | AVAV | 2026-12-08 | +33.8398 | 2026-12-09 | 2026-12-21 | 4 | `6f1bc18e` | AeroVironment FQ2 FY27 beat, record backlog, raised FY27 guide; after-close 16:10 ET · already in watch overflow (D2 12-10) |
| 3 | `top-5` | VSXY | 2026-12-03 | -28.3245 | 2026-12-03 | 2026-12-16 | 1 | `667f2f72` | Q3 results and wind-down of Adore Me (8-K 2.02/2.05/7.01); pre-open 12:31Z |
| 4 | `top-5` | CHWY | 2026-12-09 | +28.2450 | 2026-12-09 | 2026-12-22 | 5 | `6f1bc18e` | Chewy FQ3 above guidance, FY guide raised, $1.25B buyback add; pre-open 07:05 ET · already in watch overflow (D2 12-10) |
| 5 | `top-5` | BIRK | 2026-12-10 | -23.0462 | 2026-12-10 | 2026-12-23 | 6 | `7564f9c9` | Birkenstock FY26 beat but FY27 guide +5-6% cc with Americas flat; pre-open 05:00 ET · already in watch overflow (D2 12-10) |
| 6 | `rest` | DNTH | 2026-12-09 | +20.9644 | 2026-12-09 | 2026-12-22 | 5 | `6f1bc18e` | Positive Phase 2 MoMeNtum data for claseprubart in MMN; $300M offering after close; pre-open 07:00 ET · already in watch overflow (D2 12-10) |
| 7 | `rest` | S | 2026-12-03 | +19.9774 | 2026-12-04 | 2026-12-16 | 1 | `667f2f72` | SentinelOne FQ3 FY27 results; against -3.76% XLK; after-close 21:12Z |
| 8 | `rest` | BHF | 2026-12-07 | -18.3189 | 2026-12-07 | 2026-12-18 | 3 | `fee2b581` | Brighthouse 8-K Item 1.02 termination of a material definitive agreement; pre-open 11:05Z |
| 9 | `rest` | NAVN | 2026-12-08 | +17.7043 | 2026-12-09 | 2026-12-21 | 4 | `6f1bc18e` | Navan FQ3 FY27: revenue +40%, first GAAP operating profit, guide raised; after-close 16:05 ET · already in watch overflow (D2 12-10) |
| 10 | `rest` | GME | 2026-12-10 | -17.5585 | 2026-12-11 | 2026-12-23 | 6 | `2bdf9551` | GameStop 600M-share at-the-market offering (8-K 8.01 + 424B5); after-close 16:21-16:25 ET |
| 11 | `rest` | ORKA | 2026-12-14 | +16.2645 | 2026-12-14 | 2026-12-28 | 8 | `e2804cf2` | Oruka week-52 EVERLAST-A Phase 2a data supporting once-yearly ORKA-001 dosing; pre-open |
| 12 | `rest` | UEC | 2026-12-10 | -15.8333 | 2026-12-10 | 2026-12-23 | 6 | `7564f9c9` | Uranium Energy FQ1 FY27 operating update; pre-open 05:30 ET · already in watch overflow (D2 12-10) |
| 13 | `rest` | DOCU | 2026-12-03 | +15.0678 | 2026-12-04 | 2026-12-16 | 1 | `667f2f72` | Docusign FQ3 FY27 results; against a software selloff; after-close 21:06Z |
| 14 | `rest` | XE | 2026-12-04 | -13.1301 | 2026-12-07 | 2026-12-17 | 2 | `fee2b581` | X-Energy 8-K Items 5.02/5.03 (management change); after-close 21:35Z |
| 15 | `rest` | SAIC | 2026-12-03 | +12.7791 | 2026-12-03 | 2026-12-16 | 1 | `667f2f72` | SAIC FQ3 results; pre-open 11:55Z |

Rank 15 (SAIC +12.7791) against rank 16 (CIEN -11.6102): no tie at the cap.

### BELOW THE CAP (30 eligible, `below-cap`, not ranked)

CIEN -11.6102 (qed 12-10, `7564f9c9`, window 2026-12-23, 6 left); MWH -11.6006 (qed 12-07, `fee2b581`, window 2026-12-18, 3 left); HRL -11.5995 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); FIZZ -11.1588 (qed 12-10, `2bdf9551`, window 2026-12-23, 6 left); VAC +10.5046 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); TSLA -10.3568 (qed 12-07, `fee2b581`, window 2026-12-18, 3 left); SYM -10.1714 (qed 12-09, `7564f9c9`, window 2026-12-22, 5 left); MMSI +10.0387 (qed 12-07, `fee2b581`, window 2026-12-18, 3 left); CNR +10.0141 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); ORA -9.6678 (qed 12-08, `6f1bc18e`, window 2026-12-21, 4 left); SNPS +8.9374 (qed 12-08, `6f1bc18e`, window 2026-12-21, 4 left); RIVN -8.6993 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); PATH -8.5013 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); NU +8.4929 (qed 12-08, `6f1bc18e`, window 2026-12-21, 4 left); BMY -8.3973 (qed 12-14, `e2804cf2`, window 2026-12-28, 8 left); CHRN -8.3132 (qed 12-04, `fee2b581`, window 2026-12-17, 2 left); TTAN +8.0763 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); CORT +7.9652 (qed 12-11, `2bdf9551`, window 2026-12-24, 7 left); GWRE -7.9484 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); ARXS -7.4739 (qed 12-07, `fee2b581`, window 2026-12-18, 3 left); CMG +6.9463 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); AD +6.8545 (qed 12-07, `fee2b581`, window 2026-12-18, 3 left); ATEN -6.4893 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); NTRS -6.4867 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); PVH +6.0600 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); PRGO -5.8894 (qed 12-09, `6f1bc18e`, window 2026-12-22, 5 left); ULTA +5.8826 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); NVDA -5.7200 (qed 12-04, `fee2b581`, window 2026-12-17, 2 left); COO +5.6767 (qed 12-03, `667f2f72`, window 2026-12-16, 1 left); GMAB -5.1218 (qed 12-04, `667f2f72`, window 2026-12-17, 2 left)

### EXCLUDED before enrichment
46 identities: 25 with expired windows plus 21 graded by D2, all listed in the dedupe section above. The 13 `below_spec_floor` items are context only.

### Unanchored passed items: none.

---

## POST-EVENT TRAJECTORY — re-sourced from D2's `CLOSED-WINDOW COHORT NOTE` series

**Definition.**
- **Source of record:** D2's `CLOSED-WINDOW COHORT NOTE` series in `Watchlist.md`. This cycle reads the five notes dated 12-06, 12-07, 12-08, 12-10 and 12-15 (lines 2249-2257), all on or after W2's previous completed run date (2026-12-06).
- **Dedupe:** on ticker + `qualifying_event_date` against all 275 identities already carried in every earlier W2 `trajectory_fixed_horizon`. That leaves **50 new rows, with 0 overlaps and 0 internal duplicates.**
- **`gap_intact_pct`** follows the 2026-W38 definition: (window-close close − pre-event close) ÷ (event-session close − pre-event close) × 100.
- **Basis:** every annotation prints all three closes, with the pre-event and event closes in each note's sanity list. Every row is therefore **`basis: closes`**. The `m_d` formula was run as a cross-check and agrees within 0.18 points. Each note's `m` reproduces from its closes to within 0.005 pts and its `d` exactly. None is UNMEASURED.
- **qed for after-close prints:** the 12-06 note's eight "Event 2026-10-27 (after-close; reaction 10-28)" rows and the "Event 2026-10-29 reaction session (after-close 2026-10-28 prints)" rows of the 12-10 and 12-15 notes take the release date as qed (10-27 and 10-28 respectively). The event close is the reaction-session close.

**This is a FIXED-HORIZON series.** One observation per identity, taken at that identity's own window close. It is not a continuation of, and must not be spliced onto, the retired 2026-W29..W38 COMMON-DATE cross-section.

### Aggregate, offered only beside the per-ticker rows that follow

| Statistic | Value |
|---|---|
| New observations | 50 |
| Median `gap_intact_pct` | 107.96 |
| ≥ 100 (move fully intact or extended) | 26 |
| < 0 (move fully reversed and beyond) | 11: UCTT, INTA, VRT, EAT, FLEX, ORCL, AXTI, SAN, BSBR, ETSY, SW |
| Median per note (12-06 / 12-07 / 12-08 / 12-10 / 12-15) | 78.25 / 121.69 / 137.61 / 8.87 / 145.70 |
| By event direction | 28 up-moves (17 intact or extended); 22 down-moves (9 intact or extended) |
| D2's own tallies (continuations : reversals, median drift) | 12-06 4:6, +1.12%; 12-07 7:3, -0.21%; 12-08 6:4, +2.02%; 12-10 2:8, +5.21%; 12-15 7:3, +3.16% |
| UNMEASURED | 0 |

All 50 rows come from the 10-27/10-28 earnings tape. Forty-two of them share the single 11-10 window close, and the other eight close on 11-09. They are five cohorts of correlated observations, not 50 independent draws, so this is a record and not a trend, and no criterion is re-derived from it. For context only, the W49 file's three cohorts had per-note medians of 146.26 / 60.00 / 72.70.

### Per-ticker series (50 new annotations, in D2 note order)

| # | Ticker | qed | Window close | m % | d % | Pre-event close | Event close | Window-close close | `gap_intact_pct` | Basis | D2 reading | Grouping | D2 note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZWS | 2026-10-27 | 2026-11-09 | -11.50 | +3.8621 | 49.15 | 43.5 | 45.18 | 70.27 | `closes` | REVERSAL | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 2 | MIR | 2026-10-27 | 2026-11-09 | +8.70 | +16.2985 | 15.41 | 16.75 | 19.48 | 303.73 | `closes` | CONTINUATION | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 3 | ENSG | 2026-10-27 | 2026-11-09 | +8.62 | -1.0917 | 169.5 | 184.11 | 182.1 | 86.24 | `closes` | REVERSAL but small | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 4 | UCTT | 2026-10-27 | 2026-11-09 | +8.55 | -17.8776 | 51.48 | 55.88 | 45.89 | -127.05 | `closes` | REVERSAL | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 5 | RUSHA | 2026-10-27 | 2026-11-09 | -8.31 | +8.1055 | 45.48 | 41.7 | 45.08 | 10.58 | `closes` | REVERSAL | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 6 | BKR | 2026-10-27 | 2026-11-09 | -7.36 | -11.3611 | 59.0 | 54.66 | 48.45 | 243.09 | `closes` | CONTINUATION | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 7 | NOV | 2026-10-27 | 2026-11-09 | -6.23 | -8.1993 | 20.55 | 19.27 | 17.69 | 223.44 | `closes` | CONTINUATION | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 8 | INTA | 2026-10-27 | 2026-11-09 | -6.08 | +10.2380 | 42.95 | 40.34 | 44.47 | -58.24 | `closes` | REVERSAL | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 9 | AXGN | 2026-10-28 | 2026-11-10 | +31.47 | +3.3299 | 37.46 | 49.25 | 50.89 | 113.91 | `closes` | CONTINUATION | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 10 | VRT | 2026-10-28 | 2026-11-10 | +16.48 | -20.0543 | 208.56 | 242.94 | 194.22 | -41.71 | `closes` | REVERSAL | cohort D (12-06; 10-27 after-close day + two 10-28 names) | 2026-12-06 |
| 11 | BLCO | 2026-10-28 | 2026-11-10 | +15.78 | +4.7549 | 17.62 | 20.4 | 21.37 | 134.89 | `closes` | CONTINUATION | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 12 | SLS | 2026-10-28 | 2026-11-10 | -14.71 | -19.3642 | 12.17 | 10.38 | 8.37 | 212.29 | `closes` | CONTINUATION | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 13 | HAYW | 2026-10-28 | 2026-11-10 | +13.51 | +12.3056 | 13.03 | 14.79 | 16.61 | 203.41 | `closes` | CONTINUATION | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 14 | STLA | 2026-10-28 | 2026-11-10 | +13.04 | -8.9744 | 4.14 | 4.68 | 4.26 | 22.22 | `closes` | REVERSAL | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 15 | DBD | 2026-10-28 | 2026-11-10 | -12.91 | -1.2571 | 66.68 | 58.07 | 57.34 | 108.48 | `closes` | CONTINUATION but small | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 16 | EVR | 2026-10-28 | 2026-11-10 | +12.51 | +0.8277 | 259.86 | 292.38 | 294.8 | 107.44 | `closes` | CONTINUATION but small | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 17 | OSW | 2026-10-28 | 2026-11-10 | +12.51 | +14.7845 | 24.95 | 28.07 | 32.22 | 233.01 | `closes` | CONTINUATION | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 18 | EAT | 2026-10-28 | 2026-11-10 | +12.21 | -11.5928 | 196.72 | 220.74 | 195.15 | -6.54 | `closes` | REVERSAL | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 19 | WING | 2026-10-28 | 2026-11-10 | +12.18 | +22.3786 | 123.52 | 138.57 | 169.58 | 306.05 | `closes` | CONTINUATION | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 20 | FLEX | 2026-10-28 | 2026-11-10 | +11.61 | -18.2092 | 83.35 | 93.03 | 76.09 | -75.00 | `closes` | REVERSAL | cohort E (12-07; 10-28 day) | 2026-12-07 |
| 21 | JLL | 2026-10-28 | 2026-11-10 | +11.14 | +12.3088 | 299.93 | 333.34 | 374.37 | 222.81 | `closes` | CONTINUATION | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 22 | CHRW | 2026-10-28 | 2026-11-10 | -11.14 | +1.0893 | 143.59 | 127.6 | 128.99 | 91.31 | `closes` | REVERSAL but small | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 23 | ORCL | 2026-10-28 | 2026-11-10 | +10.73 | -18.3755 | 130.53 | 144.54 | 117.98 | -89.58 | `closes` | REVERSAL | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 24 | LII | 2026-10-28 | 2026-11-10 | -10.59 | +4.5966 | 372.05 | 332.64 | 347.93 | 61.20 | `closes` | REVERSAL | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 25 | AXTI | 2026-10-28 | 2026-11-10 | +10.56 | -38.9407 | 58.23 | 64.38 | 39.31 | -307.64 | `closes` | REVERSAL | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 26 | LH | 2026-10-28 | 2026-11-10 | +8.78 | +2.9507 | 331.17 | 360.25 | 370.88 | 136.55 | `closes` | CONTINUATION | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 27 | TEX | 2026-10-28 | 2026-11-10 | +7.43 | +6.8953 | 49.68 | 53.37 | 57.05 | 199.73 | `closes` | CONTINUATION | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 28 | ODFL | 2026-10-28 | 2026-11-10 | -7.33 | -3.0579 | 187.03 | 173.32 | 168.02 | 138.66 | `closes` | CONTINUATION | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 29 | GEHC | 2026-10-28 | 2026-11-10 | +6.62 | +10.3271 | 71.11 | 75.82 | 83.65 | 266.24 | `closes` | CONTINUATION | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 30 | DAN | 2026-10-28 | 2026-11-10 | -6.32 | -6.2402 | 27.2 | 25.48 | 23.89 | 192.44 | `closes` | CONTINUATION | cohort F (12-08; 10-28 day) | 2026-12-08 |
| 31 | SAN | 2026-10-28 | 2026-11-10 | -6.26 | +7.4423 | 12.47 | 11.69 | 12.56 | -11.54 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 32 | BSBR | 2026-10-28 | 2026-11-10 | -6.20 | +8.8106 | 4.84 | 4.54 | 4.94 | -33.33 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 33 | BSX | 2026-10-28 | 2026-11-10 | -5.84 | +5.3500 | 45.06 | 42.43 | 44.7 | 13.69 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 34 | GRMN | 2026-10-28 | 2026-11-10 | -5.82 | +5.9264 | 289.34 | 272.51 | 288.66 | 4.04 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 35 | ETSY | 2026-10-28 | 2026-11-10 | +5.35 | -6.3346 | 87.66 | 92.35 | 86.5 | -24.73 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 36 | SW | 2026-10-28 | 2026-11-10 | -5.20 | +9.9926 | 42.54 | 40.33 | 44.36 | -82.35 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 37 | GKOS | 2026-10-28 | 2026-11-10 | +33.65 | -2.5940 | 181.43 | 242.48 | 236.19 | 89.70 | `closes` | REVERSAL but small | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 38 | BHC | 2026-10-28 | 2026-11-10 | +28.76 | -6.9585 | 6.92 | 8.91 | 8.29 | 68.84 | `closes` | REVERSAL | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 39 | PRCH | 2026-10-28 | 2026-11-10 | +28.16 | +5.0742 | 16.3 | 20.89 | 21.95 | 123.09 | `closes` | CONTINUATION | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 40 | NOW | 2026-10-28 | 2026-11-10 | -26.95 | -9.1730 | 150.13 | 109.67 | 99.61 | 124.86 | `closes` | CONTINUATION | cohort G (12-10; 10-28 day, SAN+BSBR one group) | 2026-12-10 |
| 41 | SFM | 2026-10-28 | 2026-11-10 | -22.58 | +1.8125 | 62.0 | 48.0 | 48.87 | 93.79 | `closes` | REVERSAL but small | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 42 | FTNT | 2026-10-28 | 2026-11-10 | -20.09 | -11.1646 | 174.08 | 139.1 | 123.57 | 144.40 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 43 | GEN | 2026-10-28 | 2026-11-10 | +15.81 | +6.4184 | 24.35 | 28.2 | 30.01 | 147.01 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 44 | CVNA | 2026-10-28 | 2026-11-10 | +15.68 | +6.8950 | 59.05 | 68.31 | 73.02 | 150.86 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 45 | BOOT | 2026-10-28 | 2026-11-10 | +15.16 | +3.0196 | 113.3 | 130.48 | 134.42 | 122.93 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 46 | AUR | 2026-10-28 | 2026-11-10 | -13.46 | +3.2917 | 5.09 | 4.405 | 4.55 | 78.83 | `closes` | REVERSAL but small | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 47 | GOOGL | 2026-10-28 | 2026-11-10 | -12.64 | +1.2543 | 324.89 | 283.82 | 287.38 | 91.33 | `closes` | REVERSAL but small | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 48 | FLS | 2026-10-28 | 2026-11-10 | +11.89 | +6.6086 | 71.81 | 80.35 | 85.66 | 162.18 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 49 | FORM | 2026-10-28 | 2026-11-10 | -11.65 | -12.1383 | 110.31 | 97.46 | 85.63 | 192.06 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |
| 50 | CHDN | 2026-10-28 | 2026-11-10 | +11.24 | +11.8473 | 81.95 | 91.16 | 101.96 | 217.26 | `closes` | CONTINUATION | cohort H (12-15; 10-28 after-close day) | 2026-12-15 |

Grouping key: each note is one shared-catalyst cohort as D2 states it, and none is an independent observation. Within cohort G, SAN and BSBR are parent and subsidiary reporting on the same day, which D2 counts as at best one observation.

### Not yet in the series — PENDING D2 ANNOTATION, and the named GAPs

- **PENDING D2 ANNOTATION, quoted from D2's most recent note (12-15) and not re-derived:** "Remaining backlog: 534 unannotated closed index rows … (16 closing 2026-11-10, RSI first; 70 closing 2026-11-11; 16 closing 2026-11-12; 22 closing 2026-11-13; 78 closing 2026-11-16; 122 closing 2026-11-17; 88 closing 2026-11-18; 15 closing 2026-11-19; 24 closing 2026-11-20; 1 closing 2026-11-23; 2 closing 2026-11-24; 7 closing 2026-11-25; 4 closing 2026-11-30; 4 closing 2026-12-01; 10 closing 2026-12-02; 8 closing 2026-12-03; 2 closing 2026-12-04; 11 closing 2026-12-07; 12 closing 2026-12-08; 1 closing 2026-12-09; 3 closing 2026-12-11; 10 closing 2026-12-14; 8 closing 2026-12-15); the next oldest window-close date is 2026-11-10 (RSI)."
  - These windows are pending, not gaps and not zeros. D2 annotates ten per run, so the backlog grows whenever new closes outpace that rate. That is D2's lane, not W2's.
- **Named GAPs (an intake identity with no index row at all): 21 new.** These are the 21 identities D2 graded on 12-08 straight from D1's FULL handoff: ALB, AZO, CYTK, APP, CMCSA, COGT, FRHC, IEP, LYFT, MANU, MOD, OC, RBLX, SAIL, SEZL, THO, TOL, UNFI, VERA, WFRD and WLY.
  - None of them has a row in any `Watchlist.md` Strategy B table.
  - Their windows close between 12-17 and 12-21, and D2 item 3 annotates index rows only, so the fixed-horizon series will not reach them.
  - The three GO names are now positions (ALB, AZO, CYTK), and the position record tracks their outcome.
  - Earlier GAPs are unchanged: EFXT, CRWV 10-14, BULL, SPOT 10-07, ARGX and ECHO.

### Repeat names
- TEX 10-28 (row 27) is a different identity from the W49 below-cap TEX 11-24.
- No other new trajectory ticker repeats an identity in the earlier series or in this cycle's intake.

### What W2 adds from its own durable record: the GRADING OUTCOME series, itemized per ticker

The cycle's grading came from the 2026-12-08 ACTIVATE window:

| Ticker | qed | D1 figure | D2 re-measured | Decision | id | Sub-pattern (D2) |
|---|---|---|---|---|---|---|
| ALB | 12-07 | -5.5792 | -5.5792 | **GO** (LOW), filled 12-09 | `cde19332` | SP3 |
| AZO | 12-08 | -6.7379 | -6.7379 | **GO** (LOW), filled 12-09 | `9e602599` | SP1 |
| CYTK | 12-08 | -13.2658 | -13.2658 | **GO** (LOW), filled 12-09 | `4671f7c0` | SP10 candidate [overlay SP3] |
| MOD | 12-04 | +32.5899 | +32.5899 | NO-GO | `da624762` | SP5 (deal pending; Samsung then signed an all-cash deal on 12-08) |
| COGT | 12-07 | -31.8950 | -31.8950 | NO-GO | `7799eb82` | PatternN [overlay SP5] |
| FRHC | 12-04 | -25.4014 | -25.4014 | NO-GO (short-form, on the retrace) | `aa924a33` | — |
| IEP | 12-04 | -18.5315 | -18.5315 | NO-GO (mechanical mcap floor) | `5e261d29` | Mechanical |
| MANU | 12-08 | +13.8967 | +13.8967 | NO-GO (mechanical ADV floor) | `d9ead87b` | Mechanical |
| UNFI | 12-08 | +13.8541 | +13.8541 | NO-GO | `265eb4e8` | SP8 |
| WLY | 12-08 | +13.3262 | +13.3262 | NO-GO (mechanical ADV floor) | `4a7488e9` | Mechanical |
| APP | 12-08 | +11.3973 | +11.3973 | NO-GO | `1d6f9dcd` | SP1 |
| SAIL | 12-08 | +11.1158 | +11.1158 | NO-GO | `0f762f12` | SP8 |
| OC | 12-08 | +9.5234 | +9.5234 | NO-GO | `f307959a` | SP10 |
| VERA | 12-07 | -8.8185 | -8.8185 | NO-GO | `54c8db03` | PatternN [overlay SP1] |
| CMCSA | 12-08 | +8.5453 | +8.5453 | NO-GO | `26a7a3ea` | SP1 |
| RBLX | 12-07 | +7.9679 | +7.9679 | NO-GO | `13495d50` | SP1 |
| THO | 12-08 | -7.1721 | -7.1721 | NO-GO | `29aca731` | SP6 + SP4c |
| WFRD | 12-08 | +6.9755 | +6.9755 | NO-GO | `ff33a825` | SP10 |
| LYFT | 12-08 | -6.8882 | -6.8882 | NO-GO | `52f924c8` | SP4 |
| SEZL | 12-07 | -6.2535 | -6.2535 | NO-GO | `d0fc948f` | SP4 |
| TOL | 12-07 | -5.4826 | -5.4826 | NO-GO | `95d49f50` | SP4c |

ARQT's add-tranche was NO-GO (`57043425`). Changes on the B lane since 12-06, none of them thesis-construction items:
- SYY and RELY closed on convergence exit fills (12-08).
- NRIX invalidation_1 exit was confirmed 12-10 and staged 12-15.
- IRTC and ARQT convergence exits were staged 12-15. IRTC is W46's top-5 GO.
- MCY research-deferral checkpoint: HOLD (12-07, `a907b18e`).
- W5 demoted SP4 on 2026-12-06 (`b4fb33e4`, 7/22 correct). Four of this cycle's NO-GOs carry SP4 or SP4c.

---

## COHORT-WIDE STRUCTURAL FINDINGS — record-read only

**S-T1 — continuation vs reversal by sign.** Of the 50 new rows, 26 are at or above 100 and 11 are below 0. Up-moves held better than down-moves: 17 of 28 up-moves are intact or extended, against 9 of 22 down-moves. The 12-10 cohort is the outlier (median 8.87, eight reversals in ten), and five of its six down-moves recovered. The sign therefore still changes cohort to cohort.

**S-T2 — dependence.** All 50 rows sit on two adjacent event days (10-27/10-28) and two window-close dates (11-09/11-10). Per D2, most of the 12-06 cohort printed its window low on 11-05 or 11-06, and several rows across the 12-10 and 12-15 notes printed lows on 10-30 or 11-05. A common tape factor is plausible, but D2 did not measure the broad tape and none is claimed. No base rate is claimed and no criterion is re-derived.

**S-T3 — the router flip reached grading for the first time since 11-09.** The 2026-12-08 ACTIVATE lasted two sessions, and inside it D2 graded 21 fresh identities, three of which became positions. The flip landed inside open windows because the 12-08 D1 FULL run re-checked the gated 12-04/12-07 names. The flip-back on 12-10 came before D2 had acted on the 19 handoffs D1 made on 12-09 and 12-10. Those 19 now sit as router-gated watch-overflow rows, and all are ranked or below-cap here.

**S-T4 — grading dependence.** None of the 50 trajectory identities has a B `thesis-construction` item, order, GO/NO-GO or position. B was DO-NOT-ACTIVATE throughout their 10-27..11-10 windows, so all 50 expired ungraded.

**S-T5 — anchor and measurement quality.** D2 reproduced every note's prior and event closes against the index rows on the expected bar dates, and `m` and `d` recomputed here from the printed closes match. None of the 50 is deal-pinned (per D2). For the intake, the arithmetic check passed 104 of 104 and the chain check found 0 defects.

---

# PART 2 — RANKED SHORTLIST (INDEX MODE)

INDEX MODE fields per row:
- (a) ticker
- (b) `qualifying_event_date`
- (c) event-day close-to-close move (D1 figure; D2 re-measured none)
- (d) window close
- (e) originating D1 decision id
- (f) one-line factual event description from D1's own record
- (g) rank
- (h) tier

**Tier is set strictly by rank (TIER PIN):** ranks 1–5 are `top-5` and ranks 6–15 are `rest`. The tables and headings around the rows are presentation only. Four steps are **not assessed (INDEX MODE)**: mispricing direction and magnitude, retrieved comparables, information-versus-sentiment, and convergence indicators.

| Rank | Tier (e) | Ticker | qed | Move % | Measured on | Window close | Sessions left from 12-16 | D1 id | Event |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `top-5` | MBX | 2026-12-09 | +64.0743 | 2026-12-09 | 2026-12-22 | 5 | `6f1bc18e` | Positive Phase 1 data for once-monthly GLP-1/GIP MBX 4291; $400M offering after the close; pre-open 07:00 ET · already in watch overflow (D2 12-10) |
| 2 | `top-5` | AVAV | 2026-12-08 | +33.8398 | 2026-12-09 | 2026-12-21 | 4 | `6f1bc18e` | AeroVironment FQ2 FY27 beat, record backlog, raised FY27 guide; after-close 16:10 ET · already in watch overflow (D2 12-10) |
| 3 | `top-5` | VSXY | 2026-12-03 | -28.3245 | 2026-12-03 | 2026-12-16 | 1 | `667f2f72` | Q3 results and wind-down of Adore Me (8-K 2.02/2.05/7.01); pre-open 12:31Z |
| 4 | `top-5` | CHWY | 2026-12-09 | +28.2450 | 2026-12-09 | 2026-12-22 | 5 | `6f1bc18e` | Chewy FQ3 above guidance, FY guide raised, $1.25B buyback add; pre-open 07:05 ET · already in watch overflow (D2 12-10) |
| 5 | `top-5` | BIRK | 2026-12-10 | -23.0462 | 2026-12-10 | 2026-12-23 | 6 | `7564f9c9` | Birkenstock FY26 beat but FY27 guide +5-6% cc with Americas flat; pre-open 05:00 ET · already in watch overflow (D2 12-10) |
| 6 | `rest` | DNTH | 2026-12-09 | +20.9644 | 2026-12-09 | 2026-12-22 | 5 | `6f1bc18e` | Positive Phase 2 MoMeNtum data for claseprubart in MMN; $300M offering after close; pre-open 07:00 ET · already in watch overflow (D2 12-10) |
| 7 | `rest` | S | 2026-12-03 | +19.9774 | 2026-12-04 | 2026-12-16 | 1 | `667f2f72` | SentinelOne FQ3 FY27 results; against -3.76% XLK; after-close 21:12Z |
| 8 | `rest` | BHF | 2026-12-07 | -18.3189 | 2026-12-07 | 2026-12-18 | 3 | `fee2b581` | Brighthouse 8-K Item 1.02 termination of a material definitive agreement; pre-open 11:05Z |
| 9 | `rest` | NAVN | 2026-12-08 | +17.7043 | 2026-12-09 | 2026-12-21 | 4 | `6f1bc18e` | Navan FQ3 FY27: revenue +40%, first GAAP operating profit, guide raised; after-close 16:05 ET · already in watch overflow (D2 12-10) |
| 10 | `rest` | GME | 2026-12-10 | -17.5585 | 2026-12-11 | 2026-12-23 | 6 | `2bdf9551` | GameStop 600M-share at-the-market offering (8-K 8.01 + 424B5); after-close 16:21-16:25 ET |
| 11 | `rest` | ORKA | 2026-12-14 | +16.2645 | 2026-12-14 | 2026-12-28 | 8 | `e2804cf2` | Oruka week-52 EVERLAST-A Phase 2a data supporting once-yearly ORKA-001 dosing; pre-open |
| 12 | `rest` | UEC | 2026-12-10 | -15.8333 | 2026-12-10 | 2026-12-23 | 6 | `7564f9c9` | Uranium Energy FQ1 FY27 operating update; pre-open 05:30 ET · already in watch overflow (D2 12-10) |
| 13 | `rest` | DOCU | 2026-12-03 | +15.0678 | 2026-12-04 | 2026-12-16 | 1 | `667f2f72` | Docusign FQ3 FY27 results; against a software selloff; after-close 21:06Z |
| 14 | `rest` | XE | 2026-12-04 | -13.1301 | 2026-12-07 | 2026-12-17 | 2 | `fee2b581` | X-Energy 8-K Items 5.02/5.03 (management change); after-close 21:35Z |
| 15 | `rest` | SAIC | 2026-12-03 | +12.7791 | 2026-12-03 | 2026-12-16 | 1 | `667f2f72` | SAIC FQ3 results; pre-open 11:55Z |

**Below the cap (`below-cap`, not ranked):** 30 identities. Details are in PART 1.

## ROUTING

- **Router-gated, not rank-gated.** W4 §C routes the ranked rows to `Watchlist.md`'s "Strategy B watch overflow" section. W4's top tier is exactly the rows whose field (h) reads `top-5`: **MBX, AVAV, VSXY, CHWY, BIRK**.
- Four of the top five (MBX, AVAV, CHWY, BIRK) and DNTH, NAVN and UEC already have D2-written 2026-12-10 overflow rows on the same ticker and qed. W4 should dedupe rather than add second rows.
- No B `thesis-construction` enqueue is owed under DO-NOT-ACTIVATE.
- Windows run from 12-16 (VSXY, S, DOCU, SAIC: 1 session left) to 12-28 (ORKA: 8 left). For any of them to be graded, a flip path (M1R via a D2a refresh request, D2's every-run router duties, or a D2 item-4 re-risking review) must write ACTIVATE inside the window, and D2 must run afterwards. The 12-08 flip shows the path can open inside a window.

## FINDINGS — zero alerts filed, zero queue items

- **Arithmetic check:** 104 of 104 clean.
- **Close-chain check:** 3 actionable-side hits (NVDA, XE and SEZL). All three are after-close releases, which the rule treats as legitimate, so there are 0 defects and no `rescreen-` items.
- **12-15 D1 EDGAR refusal (every mover unanchored):** already alerted (`c140a310`, D1 `routine_run_warning`), so W2 adds nothing.
- **The degraded 12-13/12-14 D1 runs had `completed` markers backfilled:** already alerted (`3e429e17`).
- **HRL anchor observation:** recorded above. It is below the cap, has no routing effect, and is D1/D2's to resolve. Not filed.
- **Marker collision to note:** this catch-up stamps `2026-W51`, the ISO week of the 12-15 run date. The next scheduled W2, on Sunday 2026-12-20, will also fall in ISO week W51. W4 should key on `run_date` / decision id, not on the marker alone.

## HONEST LIMITS OF THIS RUN

- **The 12-15 session is effectively uncovered.** D1 passed nothing because no release time could be fixed, which is a D1 source failure, not a quiet tape. The 12-11 and 12-14 screens are degraded and their passes were not BigQuery-deduped by D1 (W2 deduped them here).
- **Figures are not broker-verified.** Every ranked figure is D1's discovery or IBKR figure. It passes the arithmetic check, but D2 has not re-measured it at thesis construction.
- **The trajectory rows are one event tape.** All 50 come from the 10-27/10-28 tape, so they are five correlated cohorts, not 50 independent draws.
