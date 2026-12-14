2026-12-14
<!-- d1_scan_through_utc: 2026-12-14T22:25:00Z -->

# Daily Market Development Scan — session 2026-12-14 (Mon), run Mon 2026-12-14

> **⚠️ DEGRADED MODE — BigQuery connector unreachable this run (token expired / re-authorization required).** All `state.*` / `perf.*` / `events.*` reads and writes were unavailable. Substitutions used: open book and live marks read directly from the **IBKR connector** (`get_account_positions`, authoritative for holdings, plus IBKR regular-session daily bars); regime, router state and per-strategy kill/drawdown state carried forward from the **prior Daily.md (2026-12-13)**, which itself carried them from 2026-12-10; "today" from the America/Denver system clock (not `state.trading_day_today`). **Not performed (require BigQuery):** `ops.sp_routine_start`/`sp_routine_end` run-logging, `ops.sp_raise_alert`, `ops.sp_report_run_issue`, and every `events.decision_log` / `events.regime_events` / `ops.heartbeat` / `ops.web_calls` write. Those writes are carried as generated, digest-checked SQL in `ops/spikes/bigquery-deauth-2026-12-14-d1-deferred-writes.md`. The existing `[Claude] ATTENTION — RE-AUTH BigQuery connector` event (created by the W1 slot on 2026-12-13) was updated with one line; no second event was created. **D1 is research-only and stages no orders, so the scan below is complete and faithful; only the BigQuery side-writes are deferred.** This is the second day of the outage: D2a, D2 and D3 hard-stop on the connector while it stays down, so yesterday's exits and thesis handoffs are still unconsumed and are carried below.

Scan window: 2026-12-13 15:30 MST → 2026-12-14 15:25 MST (about 24 hours). The start is the prior `Daily.md` marker `2026-12-13T22:30:00Z`; git agrees (last Daily.md commit 2026-12-13T22:23:34Z). One completed session: **Mon 12-14**.

SCAN MODE: **FULL for B** (ACTIVATE, carried from 2026-12-10 because `state.current_regime` is unreadable and no re-score has run). A, D and E are GATED (DO-NOT-ACTIVATE, carried), and nothing was evaluated for them. C is `HYBRID ACTIVATE (FOMC-only)`, and no FOMC is in the window.

- **Indices (IBKR daily bars).** SPY 705.29 → **697.43 (−1.11%)** and SPX 7,066.17 → **6,984.49 (−1.16%)**, below 7,000 and in correction territory for Q4. Dow 48,499.55 (−1.01%) and Nasdaq Composite 23,308.75 (−1.18%) come from news closes. Early gains of about +0.5% faded through the session.
- **Volatility.** VIX 23.25 → **24.61** (IBKR CBOE bar). Still below 25, so still outside HIGH.
- **What drove it.** AI-financing worries came back (Nscale pause, the Nvidia 10-Q neocloud warning, Oracle's ~$20B financing need ahead of its print), and the Fed sounded hawkish: Musalem said more hikes are possible "through the spring", with a January hike priced at about 75%. Semis, tankers, metals, autos and housing names led the declines. BMY fell 8.4% on a Phase 3 miss.
- **Rates, FX, metals, oil.** 10-year about 4.85% (−5bp; Treasuries rallied as a hedge) and 30-year 5.24%. DXY about 105.5 (firmer). Gold about 3,700–3,715 (about −$28). **Brent (BZUSD, provisional same-evening read) 84.53 on 2026-12-14**, against 84.77 on 2026-12-11 in the same FMP series (−0.28%). Bitcoin about 47k. Apart from Brent, these are intraday or news figures, not settled closes.
- **Breadth.** **46.91** for 12-14 (Barchart `$S5TH`, stamped 17:00 ET), down from 49.10 and 3.09 below D2a's 50 line. See EQUITY-BREADTH OBSERVATION.

## TL;DR

- **Exits triggered: 2 (both carried, still unstaged because D2 is halted).**
  - **IRTC (B), convergence target:** it closed 112.43 on 12-14, still through its $111 target.
  - **NRIX (B), invalidation_1:** met on 12-08. The ASH data does not reverse it.
- **New entry candidates: 5 (Strategy B thesis handoffs).**
  - New today: **BMY** (−8.40%) and **ORKA** (+16.26%).
  - Carried from 12-13 because D2 has not consumed them: GME, FIZZ and CORT.
- **Add candidates: none.** All 23 tickers were declined at the hard gate, because `invalidation_status` is unreadable.
- **Watchlist changes: none.**
- **Regime review: no D1 flag.** The Gulf mine claims sit inside the open structure (the US denies them), and nothing resolved. VIX 24.61 stays out of HIGH. Breadth 46.91, below 50, is a measured input for D2a.

Park: VOO-only pin NOT VERIFIED (BigQuery down; IBKR shows idle capital in VOO only, 10.6944 sh; settled cash −$401.88, a park cover is D2a's and is still owed)

Paper book (J): stopped (COST STOP inferred from the last recorded readiness, 588 realized calls and net −0.52% on 12-10; the futility query was unreadable, so no fetch, reader or write was run)

## DEVELOPMENTS

### 1. Market-wide breaking events

- **Gulf: escalation claims, no resolution.**
  - The IRGC claimed three tankers hit mines on Sunday 12-13 and four more on Monday, and later put the tally at 5–6 hulls. CENTCOM said no vessel was struck by a mine in international passage and that the primary lanes are clear. UKMTO confirmed only one incident: a tanker struck by an "unknown projectile" NE of Limah, Oman (12-12/13).
  - Iran also claimed a strike on Kuwait's Ali Al Salem airbase and a downed MQ-9. Neither is confirmed.
  - The US blockade of Iranian ports continues, and Hormuz is still effectively closed (straits.live, day ~289). There is no ceasefire or settlement.
  - Trump said on 12-13 that he would likely veto a defense bill restricting offensive action against Iran, and that the US "may go offensive and just finish it all up".
  - Oil did not react: Brent 84.53, flat on Friday's close.
  - Sources: straits.live; Al Arabiya (12-13); political.org.
- **G20 Miami (12-14 and 12-15).** Trump hosts Xi for dinner on Tue 12-15. The White House says no announcements are expected. The US–China truce expiring 01-10 is still unsigned; the only commitment is Trump's "we'll extend it" (12-10). Sources: Business Times, AP.
- **AstraZeneca–Rhythm (RYTM).** The FT (12-13) says AstraZeneca is "closing in" on a ~$10B deal. **No signed agreement was found in the window.**
- No material bankruptcies, disasters or unscheduled enforcement actions were found. No signed in-window deal above $10B was found.

### 2. Scheduled events that resolved in the window

- **Earnings (Nasdaq key-less calendar, ≥$2B).** The 12-14 calendar has two ≥$2B reporters, both after the close, so both react on 12-15 (the next D1's screen):
  - **ORCL — FQ2 FY27 (quarter ended 11-30), released 12-14 after the close (8-Ks about 16:13–16:16 ET).**
    - Revenue $22.1B (+38%) against about $21.3B consensus. Adjusted EPS $2.04, a $0.11 beat. OCI $10.0B (+146%).
    - FQ3 guide: revenue +36–40%, adjusted EPS $2.03–2.11. FY27 revenue above $90B, and FY27 capex of $90–95B was reaffirmed.
    - FQ2 free cash flow was −$24.4B. The quarter included $10B of equity (86.2M shares at $116) and $10B of notes.
    - RPO is $638B, but sources disagree with FQ1's $664B, so that figure is unconfirmed.
    - The after-hours reaction is **unresolved**: one source has the stock about +4% from a $98.65 close, and another says it fell.
    - Sources: raydn.us, visnoinvest (citing the 8-K), and the SEC index for accession 0001193125-26-495937.
  - **ABVX:** the company calendar listed results for 12-14 at 16:00 ET. **No release was found, so the event is unresolved.**
- **Macro.** No major US release on 12-14. Empire State and PPI are due Tue 12-15 at 08:30 ET, retail sales on 12-16 and Philly Fed on 12-17.
- **Fed speakers.**
  - Musalem (CNBC, 12-14): "a few more" hikes are needed.
  - Kashkari (CBS, 12-13): "inflation is still too high".
- **FDA.**
  - **VNDA, Quimilza (imsidolimab, GPP):** Complete Response Letter, announced in a Vanda press release on 12-11 at 17:30 ET, ahead of the 12-12 PDUFA date. It cites third-party manufacturing inspection and container-closure validation, with no efficacy or safety deficiency. ANAB is a financial collaborator; at about $1.4B (inferred) it is below the cap rail.
  - No other ≥$2B PDUFA outcome on 12-13 or 12-14 was found. The search was not exhaustive.

### 3. Large single-name moves (FULL-mode screen; `research-screen` row deferred, `ops/spikes/bigquery-deauth-2026-12-14-d1-deferred/single_name_screen/`)

**Population.** 2,071 US-listed names ≥ $2B from the key-less Nasdaq screener.
- 2,064 had a dated 12-14 4:00 PM ET chart point. CCZ, ENJ, OGN and SIM had no 4:00 PM point, and OXY.WS had no data.
- BRK/A and BRK/B returned no Nasdaq data on either the slash or the hyphen form, so both were measured on IBKR: BRK B and BRK A were each +0.12%.
- 748 moved ≥2% and 138 moved ≥4.75%.
- Event identification for the 138:
  - an EDGAR submissions batch for 135 of them (paced, so there were no rate-limit failures);
  - 7 batched Parallel searches over about 75 names and 5 themes;
  - one search to confirm the issuer sources for BMY and ORKA.
- 11 candidates were measured on IBKR daily bars. The ~610 names moving 2–4.75% were not event-checked.

**Layer-2 passes at or above B's 5% floor: 2.**

| Name | Move | IBKR closes | Anchor (release) | Event | Conv. |
|---|---|---|---|---|---|
| BMY | −8.40% | 59.90 → 54.87 | 12-14 pre-open (Business Wire 06:59 ET) | Phase 3 LIBREXIA Stroke (milvexian, with J&J) missed its primary endpoint; only LIBREXIA AF (Q1 2027) remains | 60 |
| ORKA | +16.26% | 94.07 → 109.37 | 12-14 pre-open (GlobeNewswire, before the 08:00 ET call; date pre-announced 12-11) | Positive week-52 EVERLAST-A data supporting yearly ORKA-001 dosing; Phase 3 start pulled into Q1 2027 | 60 |

Prior ≥5% sessions inside each window:
- BMY: 0.
- ORKA: 1 (12-07, −5.21%).

ORKA also filed 424B5s after the 12-14 close for a follow-on offering. That prices into 12-15, not this session.

**Rejected (9, IBKR-measured).**
- **USAR −15.20%: own event, but the cap rail is disputed.** A $300M registered direct offering priced at a 15% discount (09:00 ET release, 8-K and 424B5). Nasdaq's screener gives a $2.43B cap, but FMP `profile-symbol` gives $0.72B. 6 other ≥5% sessions in the window.
- **STLA −8.08%: anchor unresolved.** RBC and Barclays downgrades, plus a reported Q1 production cut at nine plants. The 12-11 after-close 6-K was not read.
- **BA −5.44%: a media report, not an issuer release.** The Air Current (12-13) reported a GE9X seal redesign, which revived 777X delay fears.
- **TTWO −9.40%: rumour only.** A GTA VI Online delay report, with no company announcement.
- **SLS −14.52%: anchor unresolved.** ASH data for SLS009; the release time and prior abstract disclosure were not established.
- **LNC +7.36%: own event too small.** A CFO appointment (8-K 5.02). The move is a rebound after −7.61% on 12-10, plus sympathy with BHF's reported sale process.
- **PRM +11.50%: anchor unresolved.** Its S&P SmallCap 600 inclusion is an index-flow event with no announcement time.
- **UTHR +5.55%: an analyst action only** (BofA upgrade).
- **PFG +4.998% on IBKR: below the 5% floor.** Chain hit: its prior_close 89.64 equals the event_close of the 12-11 item, which was ANCHOR_UNRESOLVED. That item is carried forward as unresolved.

No signed all-cash deal target appeared, so the deal-pinned rail did not fire.

**Cross-row chain check** (done by hand against the 12-13 deferred row, because BigQuery is down):
- PFG: as above.
- LNC: its prior_close equals the event_close of a different, theme-coded 12-11 tuple. No disposition conflict.

**Compact codes (Nasdaq discovery basis):**
- THEME_SEMIS_AI, 13.
- THEME_TANKERS, 11.
- THEME_METALS, 10: the Wells Fargo copper cut plus gold weakness.
- THEME_AUTOS, 8.
- THEME_HOUSING_RATES, 7.
- THEME_TRAVEL, 4.
- THEME_CRYPTO, 4.
- ANCHOR_UNRESOLVED, 7: LKFT, IX, LEGN, ACHR, WULF, MAAS and TNGX had filings whose content was not read.
- NONE_FOUND, 52, including BRVE +24.45%, MGRT −13.25%, CRSP −8.26% and USLM −7.82%.
- NOT_CHECKED_NEAR_FLOOR, 9.
- HELD_POSITION, 2.

**Agreement:** both 2, ai_only 0, rule_only 8.

### 4. Sector-level moves (`research-screen` row deferred, `…/sector_screen/`)

All 11 SPDR sector ETFs were measured on IBKR bars from the registry ids, and every 12-11 close matched the 12-13 file. The benchmark is SPY −1.11%.
- **Passed:**
  - **XLC −1.92%** (110.98 → 108.85; conviction 45): TTWO −9.4%, META about −4% and PINS −5.3% on the AI-jitters and rates tape.
  - **XLK −1.85%** (156.07 → 153.19; 45): the chip sell-off (NVDA −3.1%; INTC, TXN, QCOM and KLAC about −5%) on AI-financing worries and the hawkish Fed, ahead of Oracle.
- **Rejected:**
  - XLB −1.52%: copper and gold miners fell, but materials ran only about 0.4pp worse than SPY.
  - XLF −1.20%: beta.
- **Below the 1% rail:** XLU +0.81% (the only notable gainer, a defensive bid), XLE −0.92%, XLI −0.84%, XLV −0.59%, XLP −0.26%, XLY +0.14% and XLRE −0.07%.

### 5. Notable commentary

- **AI-infrastructure financing.**
  - Morningstar (12-14) says Oracle needs about $20B more, half debt and half equity, calls the plan questionable, and flags its OpenAI concentration. The options market implied about a 15–17% ORCL move.
  - Nscale's Monarch (WV, Anthropic-linked) campus is in a "managed ramp-down", with financing expected in Q1 2027 (CNBC 12-11).
  - The Nvidia 10-Q warns that neocloud partners face delayed capital raising. Lutnick testifies on chip exports on 12-17.
- **Fed:** Musalem and Kashkari, as above. The BoE, ECB and BoJ are all expected to hike this week.
- **Sell-side:**
  - Jefferies downgraded EXPE to Hold and cut its target from $325 to $280 (12-14).
  - Wells Fargo cut its copper forecast and downgraded FCX and SCCO.
  - BofA upgraded UTHR and LSCC.
  - BMO downgraded SHW on housing weakness.
  - RBC and Barclays downgraded STLA.
- **Calendar:** Micron reports Thu 12-17, and Anthropic's lockup expires on 12-15.

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical exit-trigger sweep.** IBKR `get_account_positions` shows the same 23 tickers plus the VOO park as on 12-13. No name is new, so there is no reconciliation lag. `state.current_positions` is unreadable, so targets come from the 12-10 file.
- **IRTC (B): EXIT TRIGGERED, convergence target (carried, re-confirmed).** It closed 112.43 on 12-14 (IBKR bar), still at or through the $111 target. D2 halted on 12-13, so no exit is staged.
- **Known targets not reached:** RVMD (177.53 against 188) and AZO (3,132.81 against 3,237.06).
- **Still unresolved:** whether ARQT (32.06) or MTRN (200.61) has crossed its target. Both eased slightly on 12-14. The first BigQuery-live sweep settles it.
- **No time exit is due.** The earliest is 2027-01-15.

**Kill-trigger sweep (carried).** `perf.kill_flags` is unreadable. As of 12-09 every flag was FALSE for B and D.
- IBKR daily P&L for 12-14: B about −$31, mostly EXPE's −$28; D about +$3. Neither book approached its line. On 12-10, D was about −11 to −12% against a 50% kill, and B about −3%.
- The interim warning and the B pairwise-correlation view could not be read. No alert was raised, because the alert sink is down.

**Thesis-invalidation check.**
- **NRIX (B): invalidation_1 met, carried.** Sanofi terminated the STAT6 collaboration target (12-08 after the close). The ASH bexobrutideg CLL data (ORR about 83–85% in prior covalent-BTKi patients; 12-13 poster, 12-14 webcast after the close) is new data on a different asset. It does not reverse the termination. Close 15.33.
- **EXPE (B): NO, watch.** −6.02% to 240.74 on Jefferies' downgrade to Hold (PT $280), with weakness in travel peers. This is an analyst view, with an AI-agent booking headline alongside. No company fundamental changed. It remains below the dividend-adjusted target of 289.52.
- **DDOG (B), criterion 2: NO.** +6.44% to 176.00, rebounding with cybersecurity names after a run of breaches.
- **SM (B), criterion 2: watch.** 26.78. The 2027 budget is still not issued; management says "early next year". The $2B Briscoe sale (12-07) cuts leverage below 1.0x.
- **MCY (B): criterion 5 review line still crossed.** 74.35 against $79. It is a review trigger, not a stop; the 10-year at about 4.85% is far from 5.5%.
- **ANDE (B): criterion 5 review line still crossed.** 40.73 against $52. Same treatment as MCY.
- **ECG (B), criterion 3: NO.** 81.77, above the 70.44 line.
- **ALB, ARQT, AZO, CYTK, MTRN, ROK, RVMD (B):** no in-window company news was found.
- **D book:** no criterion touched. No company news in the window for AMZN, DIS, GEV, GOOGL, ISRG, RTX, TSM or UBER.
- **Price-level dividend netting** (`state.price_level_criterion_drift`): unreadable. No price-level criterion sits near breach apart from MCY's and ANDE's review lines, which are already crossed.

**Watchlist candidates.** No development changes an existing candidate. The B four-part identity dedupe for the five handoffs could not be read (BigQuery down); D2 runs it before enqueueing.

## ANALYSIS — OPPORTUNITY CHECK

Reactive set: A, B, C, E. A and E are gated. C is limited to its FOMC-only carve-out, and no FOMC is in the window.
- **B: two new candidates, BMY and ORKA.** Each clears B's frozen ≥5% close-to-close test on its reaction session (IBKR), has an identified own event with an issuer release time, and was judged significant at Layer 2. GME, FIZZ and CORT are carried from 12-13; their windows run from 12-10 and 12-11, so they are still open. Next step: full thesis construction in a separate session, per Strategy.md.
- **Considered and not routed:** USAR (cap rail disputed), the anchor-unresolved names, BA and TTWO (a report or a rumour), and LNC, PRM and UTHR (event too small, index flow, or an analyst action).
- **ORCL** printed after the close. Its reaction is 12-15's, for the next D1 screen.
- **Same-name exclusions:** none of the five is held in any strategy.

## ANALYSIS — ADD-CANDIDATE CHECK

**0 of 23 tickers flagged.** All 23 (27 tranches) were declined at the hard gate: `state.current_positions.invalidation_status` is unreadable, so "unbreached" cannot be affirmatively confirmed. EXPE (−6.02%) is the only material dip; it was declined at the gate, not judged. The `add-candidate-review` row is deferred to `…/add_candidate_review/`. Its marks are IBKR 12-14 closes against blended account cost, and that basis is stated in the row.

## ANALYSIS — REGIME CHECK

- **Measured triggers (left to D2 / D2a).** VIX closed at 24.61 (out of HIGH since 12-11). Breadth 46.91 is below 50. SPY 697.43 is below both its 50-day and 200-day averages. These are D2's and D2a's mechanical calls, from rows that cannot land until re-auth.
- **Geopolitical (this check's own producer role): no flag.**
  - **Escalation:** the IRGC mine and airbase claims continue inside the open Gulf structure, and the US denies them. `shock_overlay` reads `latent` (carried), no new channel opened, and Brent did not move (84.53 against 84.77). That is not a qualifying shock event.
  - **Resolution:** no ceasefire, settlement, blockade lift or reopening is in force, so there is no qualifying resolution event.
- **The hawkish-Fed and AI-financing tone** is a market condition, not one of the router's defined triggers.

## EQUITY-BREADTH OBSERVATION

**Value: 46.91 for 2026-12-14. The row is DEFERRED** (`events.regime_events`, `TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT`, in `…/breadth_regime_event.sql`).
- **Source.** Barchart `$S5TH` read "46.91 −2.19 (−4.46%) 17:00 ET" and "Quote Overview for Mon, Dec 14th, 2026", fetched at about 17:40 ET.
- **Previous close.** 49.10, which equals the stored 12-11 value.
- **Settlement.** The on-page time of 17:00 ET is after the close, so the value is settled.
- **EODData** showed a pre-close stamp of 15:50 ET (unsettled) and was not used. Barchart is therefore the single usable Barchart/EODData source.
- **Not an exact repeat.**
- **ChartRow** still stated "as of market close, Dec 11, 2026" (243 of 496, 49%), one session behind. That is a publish-time race; the late re-read is recorded in the deferred-writes record. No ChartRow 12-10 count is on record, so the lagged day-over-day gap cannot be computed.
- **MacroMicro** was not probed; its weekly re-probe rides on Sunday.

## RECOMMENDED ACTIONS

- **Exit (B) IRTC** — convergence target hit: it closed 112.43 on 2026-12-14 (IBKR regular-session bar), still through the $111 convergence target. Carried from 12-13 because D2 halted; this is a mechanical exit per Strategy.md.
- **Exit (B) NRIX** — invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release, 12-08 after the close). Carried because the position is still open.
- **New entry (B) BMY** — the Phase 3 LIBREXIA Stroke trial missed its primary endpoint (Business Wire 2026-12-14 06:59 ET, pre-open). Anchor 2026-12-14, −8.40% on 12-14. Full thesis construction required in a separate session.
- **New entry (B) ORKA** — positive week-52 EVERLAST-A data and a Phase 3 acceleration (GlobeNewswire 2026-12-14, pre-open). Anchor 2026-12-14, +16.26% on 12-14. Full thesis construction required.
- **New entry (B) GME** — carried from 12-13 (D2 halted): a 600M-share at-the-market offering, anchor 2026-12-10 (after close), −17.56% on 12-11. Full thesis construction required.
- **New entry (B) FIZZ** — carried from 12-13: an FQ2 FY27 EPS miss, anchor 2026-12-10 (after close), −11.16% on 12-11. Full thesis construction required.
- **New entry (B) CORT** — carried from 12-13: the FDA extended the relacorilant review, anchor 2026-12-11 (pre-open), +7.97% on 12-11. Full thesis construction required.

```yaml d1_actions
- action: exit
  ticker: IRTC
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "EXIT TRIGGERED (mechanical, convergence target): IRTC closed 112.43 on 2026-12-14 (IBKR regular-session daily bar; 113.18 on 12-11), at or through the $111 convergence target; carried from 12-13 because D2 halted"
- action: exit
  ticker: NRIX
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "B:NRIX:2026-11-15 invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release 2026-12-08 after close); carried because the position is still open; the 12-13/12-14 ASH bexobrutideg data does not reverse it"
- action: thesis
  ticker: BMY
  strategy: B
  qualifying_event_date: 2026-12-14
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-14-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "Phase 3 LIBREXIA Stroke (milvexian) missed its primary endpoint (Business Wire 2026-12-14 06:59 ET, pre-open); reaction 12-14 -8.40% (59.90 -> 54.87); 0 prior >=5% sessions"
- action: thesis
  ticker: ORKA
  strategy: B
  qualifying_event_date: 2026-12-14
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-14-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "Positive week-52 EVERLAST-A data supporting yearly ORKA-001 dosing, Phase 3 to Q1 2027 (GlobeNewswire 2026-12-14, pre-open, before the 08:00 ET call); reaction 12-14 +16.26% (94.07 -> 109.37); 1 prior >=5% session (12-07 -5.21%); follow-on offering filed after the 12-14 close"
- action: thesis
  ticker: GME
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "Carried from 12-13 (D2 halted): 600M-share at-the-market offering (8-K/424B5 2026-12-10 16:21-16:25 ET, after close); reaction 12-11 -17.56% (25.23 -> 20.80); 0 prior >=5% sessions"
- action: thesis
  ticker: FIZZ
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "Carried from 12-13 (D2 halted): FQ2 FY27 EPS $0.36 vs ~$0.45, aluminum margin squeeze, 10-Q 2026-12-10 17:10 ET (after close); reaction 12-11 -11.16% (39.61 -> 35.19); 0 prior >=5% sessions"
- action: thesis
  ticker: CORT
  strategy: B
  qualifying_event_date: 2026-12-11
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "Carried from 12-13 (D2 halted): FDA extended the relacorilant NDA review to 2027-03-17 (Corcept, 2026-12-11 08:00 ET, pre-open); reaction 12-11 +7.97% (69.05 -> 74.55); 3 prior >=5% sessions"
```
