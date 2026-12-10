2026-12-10
<!-- d1_scan_through_utc: 2026-12-10T22:35:00Z -->

# Daily Market Development Scan — session 2026-12-10 (Thu)

Scan window: 2026-12-09 22:00 MT → 2026-12-10 15:35 MT. The start is the prior `Daily.md` marker `2026-12-10T05:00:00Z`. Git agrees: the last Daily.md commit is 2026-12-10T05:11:35Z (the OPS2-hosted 12-09 scan). One session (Thu 12-10) is in the window, so there is no gap.

SCAN MODE: **FULL for B**, which reads `ACTIVATE` (M4 2026-12-08, read live from `state.current_regime`). The last single-name row was already FULL, so the gated-name re-check does not run. A (DO-NOT-ACTIVATE), D (DO-NOT-ACTIVATE) and E (DO-NOT-ACTIVATE — PENDING div-E-202612-1) are GATED, and nothing was evaluated for them. C is `HYBRID ACTIVATE (FOMC-only)`, so only its carve-out class is evaluated; no FOMC is in the window.

- **Indices (closes).**
  - SPY 724.75 → **703.50 (−2.93%)** and SPX 7,258.07 → **7,045.79 (−2.92%)**, both IBKR daily bars.
  - Dow 49,140.21 (−3.14%, its worst day since 11-05), Nasdaq Composite 23,333.80 (−3.03%) and Russell 2000 about −3.0% (Invezz, Yahoo; one source each).
  - Stocks fell all session and closed near the lows. S&P 500 breadth was 29 advancers against 470 decliners (ChartRow).
- **Volatility.** VIX 20.73 → **about 26.2** (IBKR CBOE bar 26.23; that feed is delayed, so the settled close is D2a's to record). That is above the 25 line into **HIGH**, a measured router trigger that D2 detects from D2a's 12-10 row (see REGIME CHECK).
- **What drove it.** Three things hit at once:
  - **AI-infrastructure financing.** Nvidia-backed Nscale paused construction of its Anthropic-linked West Virginia campus pending financing. Barclays tied part of Caterpillar's backlog to it, and CAT fell 7.8%.
  - **Nvidia.** Its delayed 10-Q (12-09) flagged material weaknesses and partners' financing delays. NVDA fell 5.5%.
  - **Fed path.** After the 12-09 hike, Morgan Stanley and Barclays now see two or more 2027 hikes, and January hike odds are about 80% (CME FedWatch).
- **Rates, FX, metals.** These are late-session levels from Leg A; no settled close table was found.
  - 10-year about 4.92% and 2-year about 4.77%, both a few bp lower.
  - USD/JPY about 161.1. DXY firmer, around 104.7.
  - Gold about 3,745–3,780 (−1.5 to −2%), silver −3.4%, bitcoin about 47.5k (−5 to −7%).
- **Oil.** Brent (BZUSD, provisional same-evening read) **89.59 on 2026-12-10**, against 89.70 on 2026-12-09 in the same FMP series. The house series stored 90.01 for 12-09 last night; that is an expected vendor restatement. Brent was flat while equities fell.
- **Breadth.** **50.89** for 12-10 (Barchart `$S5TH`, stamped 16:47 ET, settled), down from 56.88. That is −5.99 points in one session and 0.89 above D2a's 50 line. See EQUITY-BREADTH OBSERVATION.

## TL;DR

- **Exits triggered: 1 — NRIX (B), invalidation_1, carried forward.** The 12-09 D1 flagged it, D2 for 12-09 halted on the late D1, and the position is still open. No convergence target or time exit was hit, and all kill flags are FALSE.
- **New entry candidates: 4 (Strategy B thesis handoffs).** BIRK (−23.05%), CIEN (−11.61%), UEC (−15.83%) and SYM (−10.17%).
- **Add candidates: none.** 0 of 27 tranches flagged.
- **Watchlist changes: none.**
- **Regime review: no D1 flag.** The Gulf attacks continue inside the open structure, with no new qualifying shock and no resolution. VIX into HIGH is a measured trigger for D2.

Park: VOO-only pin verified

Paper book (J): 120 calls, 588/30 realized, net_mu -0.52%, ready=FALSE

## DEVELOPMENTS

### 1. Market-wide breaking events

- **AI-infrastructure financing scare (reported overnight into 12-10).**
  - Nscale (Nvidia-backed) paused construction of its Monarch campus in West Virginia, which is linked to Anthropic, pending financing.
  - Barclays tied CAT's backlog to the project, and CAT fell 7.8%. CoreWeave fell 6.4% and Nebius 10.1%. Blue Owl shelved the sale of its Stack APAC data-center platform (Bloomberg).
  - A JPMorgan report says an unnamed AI cloud provider cut its 2027 capex.
  - Sources: Reuters via Mecklenburg Times, CNBC via Markets Brief, Yahoo Finance, Invezz.
- **Nvidia.** The 12-09 10-Q (no restatement, but material weaknesses and export-control fine risk) weighed all day. Huang testified behind closed doors to the House Intelligence Committee on 12-10. NVDA fell 5.5%.
- **Iran / Hormuz / Gulf (channel: the US blockade of Iranian ports plus Iran's restriction of Hormuz).** No ceasefire, settlement, blockade lift or reopening is in force.
  - Attacks: early 12-10, Iran's navy said another tanker caught fire after hitting a mine in the eastern strait (an Iranian claim, unverified). Six tankers are idling away from the Fujairah and Sohar transfer hubs (Bloomberg via Iran International, 09:12 UTC). JMIC rates the Gulf of Oman threat "substantial".
  - Diplomacy is statements only. France and China called for an unconditional reopening, and the UK offered mine-clearing. US officials pressed shipowners to resume transits but offered no extra escorts.
  - Sources: Xinhua, UANI update 12-10, HNGN, Iran International.
- **US funding (the CR expires 23:59 ET Fri 12-11).** The House passed a stopgap to 2027-03-19 on 12-09 (344-74). Thune filed cloture on it, with the vote expected Friday, and said the Senate will pass a short-term bill before the deadline. Nothing is enacted yet (Roll Call, CNN, AA).
- **Trade.** Trump said the US-China truce, which expires 01-10, will be extended, and that he will meet Xi next week (ET live blog; not primary-verified).

No material bankruptcies, disasters or unscheduled enforcement actions found. No in-window deal above $10B was found.

### 2. Scheduled events that resolved in the window

- **US November CPI (BLS, 08:30 ET).** Headline −0.1% m/m and 3.7% y/y. Core +0.2% m/m and 2.9% y/y. Both were in line with consensus.
  - Energy fell 4.6% m/m (gasoline −8.6%), food rose 0.5%, shelter 0.4%.
  - Jobless claims were 193k (consensus about 191k).
  - The print did not move January hike pricing much (about 76% → about 80%).
- **SNB (09:30 CET):** held at 0%.
- **Earnings (Nasdaq key-less calendar, ≥$2B).** Each is verified against the issuer's own release.
  - **BIRK** — Q4 and FY26 (6-K, release 11:00 CET = 05:00 ET).
    - Q4: revenue EUR 610M (+16%), adj EBITDA margin 29.6%, adj EPS EUR 0.52.
    - FY27 guide: constant-currency revenue +5–6%, with the Americas flat.
    - Stock −23.05%.
  - **CIEN** — FQ4 FY26 (07:00 ET).
    - Revenue $1.80B (+33%), adj EPS $1.89.
    - Gross margin was hit about 3.4 points by an E&O inventory charge.
    - FY27 revenue guide raised to $8.60B ±$200M, plus a new $5.0B buyback.
    - Stock −11.61%.
  - **UEC** — FQ1 FY27 operating update (05:30 ET, 8-K 2.02): production 80,399 lb (+17%), cash cost $30.91/lb, FQ2 guide 110–125k lb, $686M liquid assets. Stock −15.83%.
  - **FIZZ** — FQ2 (wire reprint only): net sales $311M (+8%), EPS $0.36 against about $0.45 consensus (MarketBeat). Stock about −2%.
  - **12-09 after-close reporters reacting 12-10 (all below the 5% floor):**
    - ADBE: FY27 revenue midpoint below the Street, about −2.2%.
    - AVGO: FY27 AI semiconductor forecast raised to $125B, about +1.9%.
    - MTN: FQ1, −3.8%.
  - **12-10 after-close reporters (they react 12-11 and belong to the next screen):**
    - COST: Q1 FY27 comps +11.0% (+7.7% ex gas and FX), EPS $5.66 including tax and tariff-refund benefits.
    - PL: FQ3 revenue $107.1M (+32%) against its own $101–105M guide. FY27 guide narrowed to $430–435M. EUR 450M contract expansion.
    - Also MRVL, HPQ, AGX, VOYA, PRGO (8-Ks after 16:00 ET).
  - **ORCL** reports 12-14, outside the window.
- **FDA:** no PDUFA decision dated 12-10 was found for a ≥$2B sponsor (third-party calendars, not checked against FDA pages); recorded as none found.

### 3. Large single-name moves (FULL-mode screen, research-screen `7564f9c9-d2de-41dd-beb1-f661996ffcc4`)

**Population.** 2,093 US-listed names ≥ $2B from the key-less Nasdaq screener.
- 2,086 had a dated 12-10 4:00 PM ET point on the chart endpoint (HQY after one retry). BRK A and BRK B had no Nasdaq print, so they were measured on IBKR (both under 2%).
- On a −2.9% tape, 1,345 moved ≥2% and 458 moved ≥4.75%.
- Event identification for the 458:
  - an EDGAR submissions batch (form type and acceptance time since 12-09 16:00 ET);
  - the 12-09 and 12-10 earnings calendars;
  - per-name searches for every up-mover and every name down 8% or more;
  - two mover-list searches.
- **24 names were measured on IBKR daily bars**, with no unresolved names. The other 436 are theme moves, listed in the row on the Nasdaq discovery basis and not IBKR-confirmed. The ~887 names moving 2–4.75% were not event-checked.

**Layer-2 passes at or above B's 5% floor: 4.**

| Name | Move | IBKR closes | Anchor (release) | Event | Conv. |
|---|---|---|---|---|---|
| BIRK | −23.05% | 32.50 → 25.01 | 12-10 pre-open (05:00 ET) | FY26 results, FY27 guide +5–6% cc | 60 |
| CIEN | −11.61% | 264.25 → 233.57 | 12-10 pre-open (07:00 ET) | FQ4 with E&O charge; FY27 guide raised | 60 |
| UEC | −15.83% | 6.00 → 5.05 | 12-10 pre-open (05:30 ET) | FQ1 operating update | 45 |
| SYM | −10.17% | 35.59 → 31.97 | 12-09 after close (evening; exact time not found) | SoftBank-affiliate block, 8.5M sh at $33.45 | 45 |

Prior ≥5% sessions inside the window:
- BIRK: 1 (11-30).
- CIEN: 4 (11-27, 11-30, 12-01, 12-04).
- UEC: 2 (11-27, 12-04).
- SYM: 1 (12-07).

CIEN, UEC and SYM also carried the day's AI-infrastructure and risk-off beta, which their convictions reflect. UEC's earlier B handoff (`thesis-UEC-B-20261105`, complete) is a different event, so this is not a duplicate.

**Rejected (18, all IBKR-measured).**
- **COTY −16.82%, ANCHOR_UNRESOLVED.** A Goldman downgrade to Sell (PT $2.80), but no publication time was found. No watchlist action.
- **Own event too small for the move:** CORT −7.05% (CFO change, 12-09 16:05 ET), PFG −8.71% (lawsuit headline on its 12-02 cyber outage), VKTX +15.57% (AbbVie takeover rumor only; no deal or price), XPEV +7.15%, CRH, BWXT, TGLS, KKR, SKYD, FRHC and SUNB (governance, dividend, buyback or insider items).
- **Event in an earlier session:** BHF −11.85% (deal ended 12-07), MWH −6.41% (offering priced 12-08), CRWV −6.41% (financing priced 12-07).
- **Theme, no own event:** CAT −7.77% (Barclays–Nscale link, a third-party catalyst), NIO +7.36%, CRBG −8.36%.
- **IBKR overrides Nasdaq discovery:** BHF −11.85% vs −14.01%, CRWV −6.41% vs −7.20%.
- **Cross-row chain hits:** CORT and VKTX chain to the 12-09 row. CORT's after-close anchor chains forward legitimately, VKTX has no anchor on either item, and no disposition changes.
- **No signed deal target** appeared, so the deal-pinned rail did not fire.
- **Theme only, 431 names:** AI hardware and semis (NBIS, APLD, CRDO, LRCX, AMD, INTC, ENTG, SNDK), AI power and construction (POWL, URI, WSC, FIX, EME, GEV), precious-metals miners (SBSW, HMY, AU, AEM, CDE, HL), life insurers and alternative managers (EQH, FG, JXN, LNC, APO, BX), crypto (MSTR, MARA, WULF, GLXY) and more. Five held names are coded HELD_POSITION.
- **Agreement:** both 4, ai_only 0, rule_only 18.

### 4. Sector-level moves (research-screen `9ad46be3-acff-4ef5-ac23-023e30f9f349`)

All 11 SPDR sector ETFs were measured on IBKR bars from the registry ids. Every 12-09 close matched the 12-09 row.
- **XLK −4.15%** (160.87 → 154.20; conviction 60): the Nscale pause and Nvidia's 10-Q hit AI hardware and semis. Broadcom held up on its raised AI outlook.
- **XLB −3.92%** (51.78 → 49.75; 45): metals and the miners, chemicals, construction materials.
- **XLI −3.63%** (168.58 → 162.46; 45): CAT, AI power and construction (POWL, URI, WSC, GEV), electrical equipment.
- **XLF −2.72%** (56.20 → 54.67; 45): banks near bear-market territory, life insurers and alternative managers.
- **Index beta (rejected):** XLV −2.27, XLY −2.01, XLE −1.64, XLC −1.63, XLP −1.62, XLU −1.92, XLRE −1.88.

All 11 sectors fell at least 1.6%. Six moved 2% or more.

### 5. Notable commentary

- **Fed path.** Morgan Stanley and Barclays raised their 2027 hike calls to at least two. Goldman Sachs AM (Rosner) says a January hike is "firmly on the table" and likely if the next CPI runs hot. TD Securities says the CPI slowdown changes little.
- **Oil and Iran.** Bessent said Iran will lose "all oil income" by month-end. Crude fell anyway.
- **Barclays on CAT** tied part of its backlog to Nscale, the day's single most market-moving note.
- **JPMorgan** (12-07, carried into the window) says an unnamed AI cloud provider cut its 2027 capex. GEV was downgraded to Neutral on peaking power orders.
- **Broadcom** raised its FY27 AI semiconductor revenue forecast to $125B from $115B (CNBC/Reuters, from the 12-09 call).
- **Time** named Anthropic CEO Dario Amodei Person of the Year.

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical exit-trigger sweep.** All 27 tranches (15 B, 12 D) were checked against the union of `state.current_positions` and live `get_account_positions`.
- Every ticker in IBKR has a book row, so there is no reconciliation lag. VOO is the park.
- **No convergence target was hit.** Closest: IRTC 108.84 against 111, RVMD 181.04 against 188, AZO 3,162.05 against 3,237.06.
- **No time exit is due.** The earliest is 2027-01-15.
- Prices are IBKR regular-session 12-10 closes.

**Kill-trigger sweep.** `perf.kill_flags` (as of 12-09) shows every flag FALSE for B and D.
- Refreshed to today's marks, D's drawdown is roughly −11 to −12%, against a 50% kill. B's is about −3%. B's deployed unit value is about 1.23, far from the 2.0 runaway line.
- The interim underperformance warning is FALSE for both strategies, so there is no alert and no heal.
- The B pairwise-correlation view returns no qualifying pairs (NULL average), so there is no alert.

**Thesis-invalidation check (Developments × open positions).** Nothing in the window meets a criterion, apart from NRIX's already-met criterion 1.
- **NRIX (B): invalidation_1 met, carried forward.** Sanofi terminated the STAT6 collaboration target (12-08 after close). The exit was flagged on 12-09, but D2 for 12-09 halted on the late D1. The position is still open (11.6904 sh), so it is flagged again. Close 15.80.
- **ECG (B), criterion 3: NO.**
  - Nscale is a neocloud developer, not a hyperscaler, and no hyperscaler or Nvidia announced a 2027 capex pull-back. Broadcom raised its AI forecast.
  - The JPMorgan "unnamed AI cloud provider" capex cut is a watch item, not a named hyperscaler.
  - Close 79.94, above the 70.44 review line.
- **DDOG (B), criterion 2: NO.** The Nscale pause is a data-center developer's financing gap. It is not an AI-lab financing failure, and no AI-native customer usage cut was reported.
- **MTRN (B): NO.** −8.73% with no Materion news. Semiconductor capex cuts and moratoria were not announced.
- **ROK (B): NO.** −3.74%. No peer guidance cut (CAT's fall is backlog sentiment, not a guide), and the close of 384.37 is above $360.
- **MCY (B): criterion 5 review line crossed.**
  - It closed 76.48, below the $79 review line, on a −3.3% market-beta day with no Mercury news.
  - That criterion is a review trigger, not a stop, so it is not an exit.
  - It feeds any MCY review; the 10-year (about 4.92%) is far from the 5.5% criterion.
- **ANDE (B): criterion 5 review line crossed.** It closed 41.90, below $52; the line has been crossed since mid-November. Same treatment as MCY: a review trigger, not an exit, with no deal or 45Z news.
- **SM (B), criterion 2: watch.** The 12-07 $2B South Texas sale removes about 46 MBoe/d from 1Q27. The 2027 guide is not issued yet, so the criterion cannot be tested.
- **ALB (B): NO.** The charge is still the 12-07 $2.3–2.6B estimate.
- **AZO (B): NO.** It rose 2.65%. The LIFO-driven margin is a quality note, not a guidance cut.
- **EXPE (B): NO.** The Gulf escalation is ongoing, but Brent is about 89.6, with no airspace closures or advisories reported in the window.
- **ARQT, CYTK, IRTC, RVMD (B): no in-window news.**
- **D book: no criterion touched.**
  - TSM: November revenue NT$561.91B, +63.5% y/y (12-10, TSMC), reinforces criterion 1.
  - AMZN: no Anthropic–AWS commitment change.
  - GEV: orders criterion is quarterly; JPM and Redburn downgrades are pre-window.
  - GOOGL: no structural remedy.
  - ISRG: reported 2027 instrument price cuts touch recurring revenue per procedure, not a decoupling.
  - RTX: new F135 awards.
  - UBER: downgrades are pre-window.
  - DIS: nothing in the window.
- **Price-level dividend netting** (`state.price_level_criterion_drift`): no price-level criterion is in breach territory except MCY's and ANDE's review lines, which carry no dividend drift.

**Watchlist candidates.** No development changes an existing candidate's status. The 12-09 B handoffs are D2's to process; none is deal-pinned by anything in this window.

## ANALYSIS — OPPORTUNITY CHECK

Reactive set: A, B, C, E. A and E are gated. C is limited to its FOMC-only carve-out, and no FOMC is in the window.
- **B: four candidates (BIRK, CIEN, UEC, SYM).** Each clears B's frozen ≥5% close-to-close test on its reaction session (IBKR), has an identified own event with a release time, and was judged significant at Layer 2. Next step: full thesis construction in a separate session, per Strategy.md.
- **Considered and not routed:**
  - COTY: anchor unresolved.
  - VKTX: rumor only.
  - CAT: third-party catalyst.
  - The 431 theme-only names. On a day like this, beta is not an event.
- **Same-name exclusions:** none of the four is held in any strategy.

## ANALYSIS — ADD-CANDIDATE CHECK

**0 of 27 tranches flagged** (decision-log `add-candidate-review` `39ec03c0-3559-47e3-b6cd-1521dcf03128`). All 27 have an evaluable `invalidation_status`.
- **NRIX: declined at the hard gate.** The exit is routed.
- **MCY and ANDE: no add.** Both sit below their review lines.
- **ARQT: not re-flagged.** It was flagged on 12-08, with nothing new since.
- **DDOG, ECG and MTRN: declined.** The AI-financing scare bears on their thesis premise, so the dip is not cleanly against an intact thesis.
- **EXPE and ROK: declined.** Their dips are market beta on a VIX regime break.
- **D tranches: declined.** D reads DO-NOT-ACTIVATE. TSMC's November revenue is recorded as thesis-reinforcing context for TSM.

## ANALYSIS — REGIME CHECK

- **Measured triggers (left to D2 / D2a).**
  - VIX closed at about 26, up from 20.73: **VIX_REGIME into HIGH**, one of Strategy.md's measured scenario-1 triggers. D2 item 4 detects it from D2a's 12-10 `TECHNICAL_SIGNAL` row, so it is not computed here.
  - SPY 703.50 is below both its SMA50 (~751) and SMA200 (~735). Whether `SPY_TREND` turns DOWN depends on the ordering of the two averages, which is D2a's mechanical call.
  - Breadth fell to 50.89, still HEALTHY by 0.89.
- **Geopolitical (this check's own producer role): no flag.**
  - The 12-09 and 12-10 tanker and mine incidents and the Houthi strike on Riyadh continue inside the Gulf structure that has been open since 2026-09-09. `shock_overlay` reads `latent`.
  - No new channel opened. The window does not move toward a qualifying-event price leg: Brent 89.70 → 89.59, well below the 101.96 midpoint.
  - There is no qualifying resolution event either. No ceasefire, settlement, blockade lift or reopening is in force. France and China's call, the UK's mine-clearing offer and Trump's truce remarks are statements only.
- **The AI-financing scare** is a market event, not one of the router's defined triggers. It is described above for D2's review context.

## EQUITY-BREADTH OBSERVATION

**Written: 50.89 for 2026-12-10** (`events.regime_events`, `TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT`).
- **Source.** Barchart `$S5TH` read "50.89 −5.99 (−10.53%) 16:47 ET" and "Quote Overview for Thu, Dec 10th, 2026". That time is after the close, so the value is settled.
- **Previous close.** 56.88, which equals the stored 12-09 value.
- **Not a carry or an exact repeat.** Low equals Close (50.89) on a day that closed near its low. That is EODData's unsettled-bar tell, and the page time here is after the close.
- **Single usable source.**
- **ChartRow.** Its 200-day count still states Dec 9 (283 of 496, 57.06%), one session behind. It was re-read at the end of the run (see the run note). There is no ChartRow 12-08 count on record, so the lagged reading neither confirms nor refutes.
- **No MacroMicro probe.** This is a Thursday run, and the probe runs only on Sunday.

## RECOMMENDED ACTIONS

- **Exit (B) NRIX** — invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release, 12-08 after the close). The criterion includes "Sanofi terminates additional Nurix-licensed programs". This is carried from the 12-09 scan because D2 for 12-09 halted and the position is still open.
- **New entry (B) BIRK** — FY26 results and FY27 guide (+5–6% cc, Americas flat), anchor 2026-12-10 (pre-open), −23.05%. Full thesis construction required in a separate session.
- **New entry (B) CIEN** — FQ4 with an E&O gross-margin charge while FY27 guide was raised and a $5B buyback added, anchor 2026-12-10 (pre-open), −11.61%. Full thesis construction required.
- **New entry (B) UEC** — FQ1 FY27 operating update, anchor 2026-12-10 (pre-open), −15.83%. Full thesis construction required.
- **New entry (B) SYM** — SoftBank-affiliate block sale of 8.5M shares at $33.45, anchor 2026-12-09 (after close), −10.17% on reaction session 12-10. Full thesis construction required.

```yaml d1_actions
- action: exit
  ticker: NRIX
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "B:NRIX:2026-11-15 invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release 2026-12-08 after close); carried from the 12-09 D1 because D2 for 12-09 halted and the position is still open"
- action: thesis
  ticker: BIRK
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: 7564f9c9-d2de-41dd-beb1-f661996ffcc4
  detail: "FY26 results and FY27 guide (+5-6% cc revenue, Americas flat), released 12-10 05:00 ET; -23.05% (32.50 -> 25.01); 1 prior >=5% session (11-30)"
- action: thesis
  ticker: CIEN
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: 7564f9c9-d2de-41dd-beb1-f661996ffcc4
  detail: "FQ4 FY26 with E&O inventory charge, FY27 revenue guide raised to $8.60B and $5.0B buyback, released 12-10 07:00 ET; -11.61% (264.25 -> 233.57); 4 prior >=5% sessions"
- action: thesis
  ticker: UEC
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: 7564f9c9-d2de-41dd-beb1-f661996ffcc4
  detail: "FQ1 FY27 operating update (80,399 lb, $30.91/lb cash cost), released 12-10 05:30 ET; -15.83% (6.00 -> 5.05); 2 prior >=5% sessions"
- action: thesis
  ticker: SYM
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 7564f9c9-d2de-41dd-beb1-f661996ffcc4
  detail: "SoftBank-affiliate block of 8.5M shares at $33.45 priced after the 12-09 close; reaction 12-10 -10.17% (35.59 -> 31.97); 1 prior >=5% session (12-07)"
```
