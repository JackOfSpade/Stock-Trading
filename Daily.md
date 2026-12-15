2026-12-15
<!-- d1_scan_through_utc: 2026-12-15T22:18:00Z -->

# Daily Market Development Scan — session 2026-12-15 (Tue), run Tue 2026-12-15

Scan window: 2026-12-14 15:25 MST → 2026-12-15 15:18 MST (one session: Tue 12-15, plus the Mon 12-14 after-hours).
Tape: SPX 6,893.76 (−1.30%), SPY 688.57 (−1.27%), VIX 25.40 (+3.2%, still HIGH), Brent (BZUSD, provisional same-evening read) 83.32 (−1.72%), $S5TH breadth 43.73 (−3.18). Hot core PPI (+0.4% m/m) and hawkish Fed talk pushed January hike odds to about 80–85% and the dollar index to about 106.75, its highest since March 2025.
SCAN MODE: BigQuery is live again (the de-auth that began 2026-12-13 has cleared). Router: A, B, D, E GATED (DO-NOT-ACTIVATE); C HYBRID (FOMC-only carve-out). The single-name screen runs in ROUTER-GATED MODE.

**TL;DR**
- Exits triggered: 3 — IRTC (convergence), ARQT (convergence, new today), NRIX (invalidation_1, carried).
- New entry candidates: none (B, A, D, E are gated; C's FOMC carve-out has no event until the 1-26/27 FOMC).
- Add candidates: none.
- Watchlist changes: 5 carried B names re-routed as `watchlist` index actions (GME, FIZZ, CORT, BMY, ORKA), because B is gated. No new names: today's screen found no anchored event.
- Regime: no review. Breadth fell to 43.73, under 50; D2/D2a classify that, not D1.

Park: VOO-only pin verified
Paper book (J): stopped, 23 call-dates, clustered excess 0.12%, 588 realized calls, net −0.52%

**Recovery note.** The 2026-12-13 and 2026-12-14 D1 runs were degraded (BigQuery down). Their run_log rows were auto-marked `completed` from commit markers, so no catch-up replay was owed and their deferred writes would have stayed stranded. This run landed them verbatim from `ops/spikes/`:
- 12-13: single-name `2bdf9551`, sector `52fb5134`, add review `18f88d06`, breadth 49.10 for 12-11.
- 12-14: single-name `e2804cf2`, sector `570433c6`, add review `7f6bd84d`, breadth 46.91 for 12-14.

The marker-backfill gap is reported as an in-run issue (`degraded_d1_marker_backfilled_completed`).

## DEVELOPMENTS

### 1. Market-wide breaking events
- **Hormuz (ongoing US/Israel–Iran war).** On 12-14/15 the IRGC claimed 5–6 "non-compliant" tankers hit mines; CENTCOM called that false. UKMTO confirmed a tanker struck by a projectile 11 nm NE of Limah, Oman, with a fire, and a dhow was attacked near Khasab. There were also reports of a drone intercepted over Kuwait and explosions in Riyadh and Sanaa. **Reaction: none in crude.** Brent fell to 83.32 from 84.78, near four-month lows, on a 2027 surplus view with Gulf output back at prewar levels. (Bloomberg oil live blog 12-14/15; Xinhua 12-15.)
- **Nvidia halts China shipments** of its export-compliant AI chips (L20, RTX Pro 5000/6000D) and cancelled the December RTX Pro 5500 trial shipments (Reuters 12-15). NVDA made a new 2026 low intraday; Taiex −2.5% and KOSPI −2.4%. A Senate export-control hearing (Lutnick) is set for 12-17.
- **Trade.** The G20 met in Miami (12-14/15), with a Trump–Xi bilateral on the evening of 12-15 about extending the tariff truce that expires 1-10; no outcome yet. US–India (tariffs reportedly capped at 17%) and US–Vietnam (20%) deals were reported 12-14.

### 2. Scheduled events resolved
- **Fed: no meeting this window.** The December FOMC was 12-8/9: +25bp to 4.00–4.25%, with a dot-plot median of two more hikes in 2027. Next meeting 1-26/27.
- **November PPI (12-15, 8:30 ET).** Headline −0.1% m/m (consensus −0.2%), core +0.4% (consensus +0.2%). After it, January hike odds firmed to about 80–85%.
- **Fed speakers.** Williams (NY Fed, 12-15): "more tightening needed". Musalem (12-14): "a few more" hikes.
- **Oracle FQ2** (reported 12-14 after the close; Reuters/USA Today): revenue $22.09B vs $21.32B est; adj EPS $2.04 vs $1.89, including an Ampere stake gain. RPO $638B, down from $664B; FCF −$24.4B. **Reaction 12-15: +9.97%** (Nasdaq discovery close). The issuer release time could not be pinned from EDGAR (see item 3).
- **Also reported 12-14 after the close:** Dave & Buster's and Kestra. On the calendar for 12-15 after the close: HEI, NDSN, WOR. Their results were not published inside this window, so they are pending, with calls on 12-16.
- **No FDA or ≥$2B M&A resolution** was found in the window.

### 3. Large single-name moves (ROUTER-GATED MODE; `research-screen` row `25ad3356`)
- **Universe and discovery.** 2,063 US names ≥$2B; 2,056 had a dated 12-15 4:00 PM ET print, and BRK A/B were measured on IBKR (−1.5%/−1.3%). 824 moved ≥2% and 100 moved ≥4.75%.
- **5% line.** The 14 names in the 4.75–5% band (plus EXPE) were decided on IBKR bars. Only **GPK** crossed, at −5.89% on IBKR (10.86 → 10.22) against Nasdaq's 10.75 prior close. **86 names moved ≥5%.**
- **Event identification failed.** SEC EDGAR refused the submissions fetch (HTTP 403). The plan pins a User-Agent that carries the owner's contact email, and this autonomous session does not send that address to an outside service without explicit owner approval. With no other free primary source, **no release time could be established**. All 84 non-held ≥5% names are recorded as `ANCHOR_UNRESOLVED` in compact form. That includes names with widely reported catalysts (ORCL earnings, NET's AI contract, ABVX on the 12-14 calendar). They are rechecked by the FIRST-FULL-RUN RE-CHECK when B re-enables. Reported as in-run issue `edgar_ua_owner_email_not_sent`.
- **Held names over 5% with no own event:** AZO −5.70% (3,132.81 → 2,954.18) and DDOG +6.27% (176.00 → 187.03).
- **Passed: none.** So no `watchlist` action today.
- **Cross-row close-chain check:** vacuous, because no item carries a real anchor.

### 4. Sector-level moves (`research-screen` row `7c1587e6`)
- **Passed:**
  - **XLE −2.26%** (58.28 → 56.96), conviction 60. Brent (BZUSD, provisional same-evening read) 83.32 on 12-15 vs 84.78 on 12-14, near four-month lows; the Hormuz incidents only floored it.
  - **XLB −2.24%** (49.10 → 48.00), conviction 45. Dollar at a 21-month high and rate repricing.
- **Rejected as beta** (SPY −1.27%): XLI −1.83%, XLF −1.58%, XLY −1.53%, XLV −1.41%, XLP −1.29%.
- **Below the 1% rail:** XLK −0.78% (internal dispersion: ORCL about +10% vs NVDA at a new low), XLC −0.77%, XLU −0.62%, XLRE −0.07%.

### 5. Notable commentary
- Morgan Stanley and Barclays now see at least two more Fed hikes in 2027. Goldman calls dollar strength "consistent with fundamentals".
- Central-bank week: ECB and BoE expected +25bp on 12-17; BoJ expected to hike 12-18.
- Pfizer guided 2027 below expectations.

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical exit-trigger sweep** (`state.current_positions` ∪ IBKR `get_account_positions`). The same 23 tickers plus the VOO park are held. Connector share counts match BigQuery for every name, including multi-tranche AMZN, DIS, GOOGL and TSM, so there is no reconciliation lag.
- **IRTC (B): EXIT TRIGGERED, convergence target.** Closed 113.90 on 12-15 (IBKR regular-session bar), at or through $111. Carried since 12-13; D2 has not run since 12-10.
- **ARQT (B): EXIT TRIGGERED, convergence target (new).** Closed 32.23 on 12-15, at or through the 32.00 target. It closed 32.06 on 12-14, so this is the first close through.
- **Not reached:** MTRN 198.08 vs 224.855 (dividend-adjusted), RVMD 175.31 vs 188, AZO 2,954.18 vs 3,237.06, DDOG 187.03 vs 202, EXPE 228.86 vs 289.52 (dividend-adjusted), CYTK 49.94 vs 57.50, ALB 76.77 vs 84.42, and every other B target.
- **No time exit is due.** The earliest is 2027-01-15.

**Kill-trigger sweep** (`perf.kill_flags`, as of 2026-12-10, refreshed against 12-15 marks).
- B: drawdown −4.2% at 12-10. D: −12.6%.
- Since then the 12-11..12-15 sessions moved the D book roughly −3 to −4% more (GOOGL, TSM, UBER, AMZN at new lows). D therefore sits around −16%, far from the 50% drawdown line.
- No flag fires. `drawdown_kill`, `runaway_review`, `evidence_kill` and `interim_underperf_warning` are FALSE for B and D. No interim-warning alert is open, so none needs healing.
- B pairwise correlation (`analytics.b_pairwise_correlation`): 15 positions, but no pair has ≥40 days of overlap (`avg_offdiagonal_corr` NULL), so the check is inert.

**Thesis-invalidation check.**
- **NRIX (B): invalidation_1 met, carried.** Sanofi terminated the STAT6 collaboration on 12-08. The positive ASH bexobrutideg data (ORR 83.3% in prior-covalent-BTKi patients; webcast 12-14 evening; BTIG Buy $32) is on a different asset and does not reverse the criterion. Close 15.43.
- **EXPE (B): NO.** −4.93% to 228.86 after −6.02% on 12-14, on the Jefferies downgrade to Hold. invalidation_4 needs a downgrade wave or a consensus FY27 EBITDA cut of more than 5%; one note is not that. Watch.
- **MCY (B): review line still crossed** (criterion 5, $79). Close 73.15, a new low, with no Mercury news. It is a review trigger, not a stop; the 10-year at about 4.86% is far from 5.5%.
- **ANDE (B): review line still crossed** (criterion 5, $52). Close 40.64, with no ANDE news.
- **ROK (B): NO.** 370.62, still above the $360 line; commentary only.
- **SM (B): NO, watch.** 26.28, a new low with crude near four-month lows. No company event; the 2027 budget is still pending.
- **ECG (B): NO.** 81.08, above 70.44.
- **ALB, ARQT, AZO, CYTK, DDOG, IRTC, MTRN, RVMD:** no in-window company event. An RVMD insider Form 4 sale is not material. AZO −5.70% has no AutoZone news.
- **D book: no criterion touched.**
  - TSM −1.8% and GOOGL at a month low on AI-capex worries, with no hyperscaler or Nvidia order-cut disclosure and no structural antitrust remedy.
  - UBER −4.4% after a Wells Fargo downgrade; an analyst view.
  - RTX won a €2.42B Patriot GEM-T contract.
  - DIS is near a one-year high on positive analyst revisions.
  - AMZN: an unverified FT report on Nvidia payment terms.
  - GEV: a Citi upgrade.
- **Price-level dividend netting** (`state.price_level_criterion_drift`). Tested against `dividend_adjusted_level`: EXPE target 289.52 (0.48 dividend netted), MTRN 224.855 (0.145), ROK 428.55 (1.45). MCY's line (81.78/79) and ANDE's line carry no dividend drift. `reference_date_declared` is FALSE on all, so the reference is the entry date, a lower bound. No price test flips on netting.

**Watchlist candidates.** No development changes an existing candidate.

## ANALYSIS — OPPORTUNITY CHECK

Reactive set: A, B, C, E. A, B and E are gated and evaluated for nothing. C reads HYBRID (FOMC-only carve-out); the next FOMC is 1-26/27, so there is no C event in the window. B's ≥5% names reach the new-entry index only as `watchlist` actions. Today none had an anchor, so there is no new B index action.

**Carried B handoffs, re-routed.** The degraded 12-13 and 12-14 runs handed off five B thesis candidates using a B ACTIVATE state carried from a stale file. The router has read B DO-NOT-ACTIVATE since 2026-12-10, so these become `watchlist` index actions. Their screen rows are now landed:
- GME, FIZZ, CORT: `2bdf9551`.
- BMY, ORKA: `e2804cf2`.

Each is still inside its 10-trading-day window. D2 runs the four-part identity dedupe before indexing.

## ANALYSIS — ADD-CANDIDATE CHECK

**0 of 27 tranches flagged** (`add-candidate-review` row `3709a238`; 15 B, 12 D, no A).
- All 27 have an assessed `invalidation_status`, so every tranche is evaluable.
- **Hard gate:** NRIX is declined (invalidation_1, exit routed).
- **IRTC and ARQT** are exits, not adds.
- **Material dips:** AZO (−5.7%) and EXPE (−4.9%). Neither has invalidating news, but B and D are router-gated, so no add of new capital is flagged.

## ANALYSIS — REGIME CHECK

**No router review.**
- **Hormuz incidents (12-14/15):** not a qualifying shock event. There was no measurable oil or currency leg: Brent fell 1.7%, and `shock_overlay` is already `latent`.
- **Nvidia China halt and G20 trade talks:** sector and narrative items with no qualifying channel move.
- **Measured triggers are D2's to detect.** Breadth fell to 43.73 (below 50; 12-10 was 50.89), and VIX held at 25.40 (HIGH).

## EQUITY-BREADTH OBSERVATION

**Value: 43.73 for 2026-12-15, written** to `events.regime_events` (`TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT`).
- **Source:** Barchart `$S5TH`, "Quote Overview for Tue, Dec 15th, 2026", 16:54 ET, so settled after the close. Previous Close 46.91 equals the stored 12-14 row.
- **Single usable source.** EODData read 44.33 at 15:43 ET, a pre-close snapshot that was not used.
- **ChartRow** stated 12-14 (232 of 496): one session behind, a publish-time race. Its lagged check of the prior row gives a gap of 0.03pp (ChartRow −2.22pp vs `$S5TH` −2.19pp for 12-11 → 12-14).

## ANALYSIS — FRONTIER-LLM CAPABILITY CHECK

Tuesday battery (prompt injection): one `hf_fs` search plus the `hf://papers/daily/latest` listing (12-15). NO CAPTURE.

## RECOMMENDED ACTIONS

- **Exit IRTC (Strategy B):** convergence target hit. Closed 113.90 on 2026-12-15, at or through $111 (mechanical).
- **Exit ARQT (Strategy B):** convergence target hit. Closed 32.23 on 2026-12-15, at or through 32.00 (mechanical).
- **Exit NRIX (Strategy B):** invalidation_1 met. Sanofi terminated the STAT6 collaboration (Nurix 2026-12-08 after the close); carried.
- **Watchlist (B new-entry index, router-gated):** GME, anchor 2026-12-10 (after-close ATM offering; reaction 12-11 −17.56%).
- **Watchlist (B new-entry index, router-gated):** FIZZ, anchor 2026-12-10 (after-close FQ2 miss; reaction 12-11 −11.16%).
- **Watchlist (B new-entry index, router-gated):** CORT, anchor 2026-12-11 (pre-open FDA review extension; reaction 12-11 +7.97%).
- **Watchlist (B new-entry index, router-gated):** BMY, anchor 2026-12-14 (pre-open LIBREXIA Stroke miss; reaction 12-14 −8.40%).
- **Watchlist (B new-entry index, router-gated):** ORKA, anchor 2026-12-14 (pre-open EVERLAST-A week-52 data; reaction 12-14 +16.26%).

```yaml d1_actions
- action: exit
  ticker: IRTC
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "EXIT TRIGGERED (mechanical, convergence target): IRTC closed 113.90 on 2026-12-15 (IBKR regular-session daily bar), at or through the $111 target; carried since 2026-12-13"
- action: exit
  ticker: ARQT
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "EXIT TRIGGERED (mechanical, convergence target): ARQT closed 32.23 on 2026-12-15 (IBKR regular-session daily bar; 32.06 on 12-14), at or through the 32.00 target"
- action: exit
  ticker: NRIX
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "B:NRIX:2026-11-15 invalidation_1 met: Sanofi terminated the STAT6 collaboration (Nurix 2026-12-08 after close); carried; the ASH bexobrutideg data does not reverse it"
- action: watchlist
  ticker: GME
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: 2bdf9551-56d2-4e27-92ee-963e3fe56d75
  detail: "B gated: index as watchlist, not thesis. 600M-share ATM offering (8-K/424B5 2026-12-10 16:21 ET, after close); reaction 12-11 -17.56% (25.23 -> 20.80); window open"
- action: watchlist
  ticker: FIZZ
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: 2bdf9551-56d2-4e27-92ee-963e3fe56d75
  detail: "B gated: index as watchlist, not thesis. FQ2 FY27 EPS miss, 10-Q 2026-12-10 17:10 ET (after close); reaction 12-11 -11.16% (39.61 -> 35.19); window open"
- action: watchlist
  ticker: CORT
  strategy: B
  qualifying_event_date: 2026-12-11
  source_research_screen_id: 2bdf9551-56d2-4e27-92ee-963e3fe56d75
  detail: "B gated: index as watchlist, not thesis. FDA extended the relacorilant NDA review to 2027-03-17 (2026-12-11 08:00 ET, pre-open); reaction 12-11 +7.97% (69.05 -> 74.55); 3 prior >=5% sessions"
- action: watchlist
  ticker: BMY
  strategy: B
  qualifying_event_date: 2026-12-14
  source_research_screen_id: e2804cf2-e27b-4ebd-a04d-2ebb20dfc95a
  detail: "B gated: index as watchlist, not thesis. LIBREXIA Stroke missed its primary endpoint (Business Wire 2026-12-14 06:59 ET, pre-open); reaction 12-14 -8.40% (59.90 -> 54.87)"
- action: watchlist
  ticker: ORKA
  strategy: B
  qualifying_event_date: 2026-12-14
  source_research_screen_id: e2804cf2-e27b-4ebd-a04d-2ebb20dfc95a
  detail: "B gated: index as watchlist, not thesis. EVERLAST-A week-52 data (GlobeNewswire 2026-12-14, pre-open); reaction 12-14 +16.26% (94.07 -> 109.37); follow-on offering filed after the 12-14 close"
```
