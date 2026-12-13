2026-12-13
<!-- d1_scan_through_utc: 2026-12-13T22:30:00Z -->

# Daily Market Development Scan — session 2026-12-11 (Fri), run Sun 2026-12-13

> **⚠️ DEGRADED MODE — BigQuery connector unreachable this run (token expired / re-authorization required).** All `state.*` / `perf.*` / `events.*` reads and writes were unavailable. Substitutions used: open book and live marks read directly from the **IBKR connector** (`get_account_positions`, authoritative for holdings, plus IBKR regular-session daily bars); regime, router state and per-strategy kill/drawdown state carried forward from the **prior Daily.md (2026-12-10)**; "today" from the America/Denver system clock (not `state.trading_day_today`). **Not performed (require BigQuery):** `ops.sp_routine_start`/`sp_routine_end` run-logging, `ops.sp_raise_alert`, `ops.sp_report_run_issue`, and every `events.decision_log` / `events.regime_events` / `ops.heartbeat` / `ops.web_calls` write. Those writes are carried as generated, digest-checked SQL in `ops/spikes/bigquery-deauth-2026-12-13-d1-deferred-writes.md`. The existing `[Claude] ATTENTION — RE-AUTH BigQuery connector` event (created by the W1 slot at 00:39 MST) was updated with one line; no second event was created. **D1 is research-only and stages no orders, so the scan below is complete and faithful; only the BigQuery side-writes are deferred.** D2a, D2 and D3 hard-stop on the connector while it stays down.

Scan window: 2026-12-10 15:35 MST → 2026-12-13 15:30 MST (about 72 hours). The start is the prior `Daily.md` marker `2026-12-10T22:35:00Z`. Git agrees: the last Daily.md commit is 2026-12-10T22:33:54Z. The window is longer than 50 hours because D1 does not run Fri or Sat. It holds one completed session, **Fri 12-11**, plus the weekend; no run was missed.

SCAN MODE: **FULL for B**, which read `ACTIVATE` on 2026-12-10 (M4 2026-12-08). That is carried forward because `state.current_regime` was unreadable, and no re-score has run since (M1R halted today). A, D and E are GATED (DO-NOT-ACTIVATE, carried), and nothing was evaluated for them. C is `HYBRID ACTIVATE (FOMC-only)`, and no FOMC is in the window.

- **Indices (IBKR daily bars).** SPY 703.50 → **705.29 (+0.25%)** and SPX 7,046.57 → **7,066.17 (+0.28%)**. Nasdaq Composite 23,587.96 (+1.09%), Dow 48,993.88 (−0.31%) and Russell 2000 2,646.16 (−0.26%) come from news closes. For the week the S&P fell 3.2% and the Russell 4.6%.
- **Volatility.** VIX 26.23 → **23.25** (IBKR CBOE bar, delayed feed). It is back below 25, so it is out of HIGH one session after entering it. That is a measured router trigger in the mirror direction, and D2 detects it from D2a's row (see REGIME CHECK).
- **What drove it.** Oil collapsed while chips rebounded.
  - **Brent (BZUSD, provisional same-evening read) 84.77 on 2026-12-11**, against 90.18 on 2026-12-10 in the same FMP series (−6.0%, −$5.41). WTI settled at 77.20, −5.75% and its lowest since early August.
  - Energy fell 5–10% and airlines rose 7–11%.
  - The SOX rebounded about 4%: AVGO +8.3%, MU +6.5%, META +5.9%.
  - There is no Iran deal behind the oil move (see §1).
- **Rates, FX, metals.** 10-year about 4.88% and 2-year about 4.74%, both about 4bp lower. DXY about 105.5. Gold about 3,744, flat. Bitcoin about 48k.
- **Breadth.** **49.10** for 12-11 (Barchart `$S5TH`), down from 50.89. That is 0.90 below D2a's 50 line. See EQUITY-BREADTH OBSERVATION.

## TL;DR

- **Exits triggered: 2.**
  - **IRTC (B), convergence target:** it closed 113.18 on 12-11, through its $111 target.
  - **NRIX (B), invalidation_1:** carried forward; the position is still open.
- **New entry candidates: 3 (Strategy B thesis handoffs).** GME (−17.56%), FIZZ (−11.16%) and CORT (+7.97%).
- **Add candidates: none.** 23 of 23 tickers were declined at the hard gate, because `invalidation_status` was unreadable.
- **Watchlist changes: none.**
- **Regime review: no D1 flag.** Brent's −$5.41 came with no ceasefire, settlement or reopening in force, so it is not a qualifying resolution event. VIX out of HIGH and breadth below 50 are measured triggers for D2 and D2a.

Park: VOO-only pin NOT VERIFIED (BigQuery down; IBKR shows idle capital in VOO only, 10.6944 sh)

Paper book (J): stopped (COST STOP inferred from the last recorded readiness, 588 realized calls and net −0.52% on 12-10; the futility query was unreadable, so no fetch, reader or write was run)

## DEVELOPMENTS

### 1. Market-wide breaking events

- **Oil: −6% with no de-escalation deal.**
  - No ceasefire, settlement or Hormuz reopening is in force, and the US blockade of Iranian ports (reimposed in July) is still in place. The IMF says Iran's seaborne exports are "at zero" (12-10).
  - Friday's drivers as cited:
    - On 12-10 the House passed its fourth Iran war-powers resolution, 213–208. It is non-binding, and the Senate rejected a similar one in November.
    - On 12-10 Gadi Eisenkot replaced Netanyahu as Israeli PM.
    - CENTCOM reports record Gulf crude exports, and the IEA still sees a 2027 surplus.
    - Thin trading and CTA selling. TD Securities said there was "no real bearish news".
  - Sources: Bloomberg/Rigzone, CNBC, Reuters via EnergyNow.
- **Gulf escalation continues over the weekend.**
  - The IRGC claimed mine strikes on tankers on 12-11, 12-12 and 12-13. Reuters (12-13) reported five tankers struck and on fire since early Sunday despite US air escorts; this is unverified.
  - Iran's Hormuz authority announced a two-year transit ban, from January 2027, on ships calling at Israeli ports (Xinhua, 12-11).
  - Bloomberg (12-13) says diplomacy is in "limbo".
- **US funding: no shutdown.**
  - The Senate passed H.R. 1520 82–14 on Friday, and the President signed it on Saturday 12-12 (AP, Roll Call).
  - It funds most agencies to 2027-03-19.
- **US–China.** Trump said he will extend the truce that expires 01-10; China has not confirmed it. Xi attends the G20 in Miami on 12-14 and 12-15, and a Trump–Xi meeting is expected there. This is a statement, not a signed extension.
- **Nvidia.** Its delayed 10-Q discloses SEC, DOJ and Commerce export-control investigations and says its internal controls "should no longer be relied upon".

No material bankruptcies, disasters or unscheduled enforcement actions were found. No signed in-window deal above $10B was found. AstraZeneca–Rhythm (~$10B, reported 12-13) is not signed.

### 2. Scheduled events that resolved in the window

- **Macro.** No material US release on Friday. PPI is due Tue 12-15 and Fed Williams speaks the same day.
- **Earnings (Nasdaq key-less calendar, ≥$2B).** The 12-11 calendar has no ≥$2B reporter. The 12-10 after-close reporters reacted on 12-11:
  - **COST** — Q1 FY27: revenue $75.77B (a beat), adjusted EPS $4.93 (in line), comps +11.0% (+7.7% excluding gas and FX). Stock −1.6%.
  - **PL** — FQ3 revenue $107.1M (+32%). The FY guide of $430–435M was below the Street. Stock −4.1%.
  - **FIZZ** — FQ2 FY27 first appeared in the 10-Q accepted 12-10 at 17:10 ET (EDGAR). EPS was $0.36 against about $0.45 consensus, and aluminum costs squeezed the margin. Stock −11.16%; see §3.
  - **AGX** — after the close on 12-10 (8-K, 16:15 ET), it raised the buyback to $300M and declared a $0.70 dividend. Stock +5.46%.
  - **GME** — not an earnings print, see §3.
  - The 12-10 scan's MRVL, HPQ, VOYA and PRGO listings were not confirmed as 12-10 reporters (MRVL reported on 12-01).
- **FDA.**
  - **CORT:** FDA extended the relacorilant NDA review to 2027-03-17 (Corcept IR, 12-11 08:00 ET).
  - **12-12 PDUFA (calendar sites only, FDA page not checked):** ANAB and VNDA, both below $2B. The outcome is unresolved.
- **ORCL** reports Mon 12-14 after the close, outside the window.

### 3. Large single-name moves (FULL-mode screen; `research-screen` row deferred, `ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen/`)

**Population.** 2,069 US-listed names ≥ $2B from the key-less Nasdaq screener.
- 2,056 had a dated 12-11 4:00 PM ET chart point.
- Ten had no 12-11 print. BRK A and BRK B returned no Nasdaq data and were not measured on IBKR this run; this is recorded in `degraded_legs`.
- 788 moved ≥2% and 182 moved ≥4.75%.
- Event identification for the 182:
  - an EDGAR submissions batch covering all 182 (52 were re-fetched at a slower pace after the SEC rate limit);
  - two mover-list searches;
  - per-name Parallel searches for 105 names outside oil, airlines and the held book.
- 17 names were measured on IBKR daily bars. The ~606 names moving 2–4.75% were not event-checked.

**Layer-2 passes at or above B's 5% floor: 3.**

| Name | Move | IBKR closes | Anchor (release) | Event | Conv. |
|---|---|---|---|---|---|
| GME | −17.56% | 25.23 → 20.80 | 12-10 after close (8-K/424B5 16:21–16:25 ET) | 600M-share at-the-market offering; proceeds may fund a non-binding eBay bid (GME is the acquirer) | 60 |
| FIZZ | −11.16% | 39.61 → 35.19 | 12-10 after close (10-Q 17:10 ET) | FQ2 FY27 EPS miss, aluminum margin squeeze | 60 |
| CORT | +7.97% | 69.05 → 74.55 | 12-11 pre-open (08:00 ET) | FDA extended the relacorilant review 90 days to 2027-03-17 | 45 |

Prior ≥5% sessions inside each window:
- GME: 0.
- FIZZ: 0.
- CORT: 3 (12-02, 12-09 and 12-10 at −7.05%), so the move is partly a rebound.

**Rejected (14, IBKR-measured).**
- **Own event too small for the move:**
  - FLEX +6.42%: Axiom spin-off approval, a procedural step; it fell −7.02% the day before and had five other ≥5% sessions in the window.
  - AGX +5.46%: the buyback after a −7.95% day.
  - DNTH +6.63%: rebounded after pricing an offering at $90.
- **Anchor unresolved:** DELL −8.85%, HBAN −6.65%, PFG −8.63%, AFRM +7.35%, AGLT +14.02%, WING +6.43% and LSCC +8.98%.
- **Rumour only:** VKTX −5.55% (an AbbVie rumour unwinding).
- **Theme, no own event:**
  - META +5.85%: JPMorgan pick plus the AI rebound.
  - TDW −9.13%: the CEO change was not the driver; it tracked oil.
- **IBKR overrides Nasdaq:** LIFE +2.76% against +7.91% on Nasdaq, which puts it below the floor.
- **Cross-row chain hits (checked by hand against the 12-10 file, because BigQuery was down):**
  - CORT's prior_close equals its 12-10 item's event_close. That item was a different event (the CFO change), and this anchor is pre-open, so no re-take was needed.
  - VKTX and PFG carry their 12-10 rejections forward.
- **No signed all-cash deal target** appeared, so the deal-pinned rail did not fire.
- **Compact codes (Nasdaq discovery basis):**
  - THEME_OIL, 69: producers, oilfield services, tankers, refiners and chemicals down; airlines and travel up.
  - THEME_NO_OWN_EVENT, 61:
    - semis up (AVGO, MU, LSCC, TER, COHR);
    - neocloud and crypto names down (CRWV, NBIS, IREN, CIFR, WULF, RIOT, MSTR);
    - software down on rates (NOW, SNOW, NET, TEAM);
    - China ADRs up (NIO, LI, BIDU);
    - bank and insurer sympathy.
  - NOT_CHECKED, 28.
  - HELD_POSITION, 5.
  - OWN_EVENT_BELOW_RAIL, 1 (MBX).
- **Agreement:** both 3, ai_only 0, rule_only 13.

### 4. Sector-level moves (`research-screen` row deferred, `…/sector_screen/`)

All 11 SPDR sector ETFs were measured on IBKR bars from the registry ids, and every 12-10 close matched the 12-10 file.
- **XLE −4.81%** (61.79 → 58.82; conviction 60): the Brent drop.
- **XLU −2.50%** (42.88 → 41.81; 45): the AI-power leg sold off again while the 10-year fell, so this is not a rates move.
- **Rejected:** XLC +1.32% (META) and XLK +1.21% (the semis rebound). Both are index-weight retraces.
- The other seven sectors moved less than 1%.

### 5. Notable commentary

- **AI-infrastructure financing.**
  - Nscale's West Virginia (Anthropic-linked) campus is paused pending financing, now expected in 1Q27, and its IPO is delayed. Bloomberg reports talks on an Nvidia credit guarantee.
  - Musk said there is "little hope" for non-investment-grade neoclouds.
  - Fed Governor Cook named AI valuations and complex AI financing as the most-cited risks in the Fed's financial-stability survey (12-11).
- **Oracle** reports 12-14 and says it needs about $20B of financing ($10B debt, $10B equity).
- **UBS** on memory, the reason given for MU's rise.
- **Sell-side on held names:** UBS cut its SM target to $47 and kept Buy; TD Cowen initiated SM at Buy.

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical exit-trigger sweep.** IBKR `get_account_positions` shows 23 tickers plus the VOO park. They match the 12-10 book of 27 tranches (15 B, 12 D), and there are no new names, so there is no reconciliation lag. `state.current_positions` was unreadable, so targets come from the 12-10 file.
- **IRTC (B): EXIT TRIGGERED, convergence target.** It closed 113.18 on 12-11 (IBKR bar; 108.84 on 12-10), at or through the $111 target. The target itself is the exit rule.
- **Other convergence targets could not be read.** RVMD (178.87 against 188) and AZO (3,165.59 against 3,237.06) are known to be short of their targets. On 12-10 every other B tranche sat further than RVMD's 3.7% from its target. ARQT (+8.98% to 32.15) and MTRN (+6.98% to 203.43) rose enough that a crossing cannot be ruled out. This is recorded for the first BigQuery-live sweep (see the deferred-writes record).
- **No time exit is due.** The earliest is 2027-01-15.

**Kill-trigger sweep (carried).** `perf.kill_flags` was unreadable. As of 12-09 every flag was FALSE for B and D.
- IBKR daily P&L for 12-11 was positive for both books (B about +$65, D about +$2), so neither drawdown approached its line. On 12-10 D was about −11 to −12% against a 50% kill, and B about −3%.
- The interim warning and the B pairwise-correlation view could not be read. No alert was raised, because the alert sink is down.

**Thesis-invalidation check.** Nothing in the window meets a criterion, apart from NRIX's already-met criterion 1.
- **NRIX (B): invalidation_1 met, carried forward.** Sanofi terminated the STAT6 collaboration target (12-08 after the close). The position is still open, 11.6904 sh, close 15.64. An ASH poster is on 12-13 and a webcast on 12-14; neither reverses the termination.
- **SM (B), criterion 2: watch.** −8.91% to 27.08 on the oil drop. UBS cut its target to $47. The 2027 guide is still not issued.
- **DDOG (B), criterion 2: NO.** −5.19% in the rates-driven software sell-off. Nothing new on AI-lab financing beyond Nscale.
- **ECG (B), criterion 3: NO.** It closed 81.46, above the 70.44 line.
- **MCY (B): criterion 5 review line still crossed.** 74.81 against $79. It is a review trigger, not a stop; the 10-year at about 4.88% is far from 5.5%.
- **ANDE (B): criterion 5 review line still crossed.** 40.30 against $52. Same treatment as MCY.
- **EXPE (B): NO.** Brent fell, which helps travel. It closed 256.17 against a dividend-adjusted target of 289.52.
- **CYTK (B): NO.** −5.12% with no new news; the Medison deal is from 12-08.
- **MTRN, ARQT, ROK, RVMD, AZO, ALB (B):** no in-window company news.
- **D book: no criterion touched.** No company news in the window for AMZN, DIS, GEV, GOOGL, ISRG, RTX, TSM or UBER.
- **Price-level dividend netting** (`state.price_level_criterion_drift`): unreadable. No price-level criterion sits near breach apart from MCY's and ANDE's review lines, which are already crossed.

**Watchlist candidates.** No development changes an existing candidate. The B four-part identity dedupe for the three new handoffs could not be read (BigQuery down). It is D2's to run before enqueueing.

## ANALYSIS — OPPORTUNITY CHECK

Reactive set: A, B, C, E. A and E are gated. C is limited to its FOMC-only carve-out, and no FOMC is in the window.
- **B: three candidates (GME, FIZZ, CORT).** Each clears B's frozen ≥5% close-to-close test on its reaction session (IBKR), has an identified own event with a release time, and was judged significant at Layer 2. Next step: full thesis construction in a separate session, per Strategy.md.
- **Considered and not routed:** FLEX and AGX (procedural or capital-return events), the unresolved anchors, VKTX (a rumour), and the 130 theme names. On an oil-collapse tape, beta is not an event.
- **Same-name exclusions:** none of the three is held in any strategy.

## ANALYSIS — ADD-CANDIDATE CHECK

**0 of 23 tickers flagged.** All 23 (27 tranches) were declined at the hard gate: `state.current_positions.invalidation_status` was unreadable, so "unbreached" cannot be affirmatively confirmed. The `add-candidate-review` row is deferred to `…/add_candidate_review/`. Its marks are IBKR 12-11 closes against the blended account cost, not per-tranche cost, and that basis is stated in the row.

## ANALYSIS — REGIME CHECK

- **Measured triggers (left to D2 / D2a).**
  - VIX closed at 23.25, down from 26.23, so it is **out of HIGH**. That is the mirror of 12-10's entry.
  - Breadth 49.10 is below D2a's 50 line.
  - SPY 705.29 is still below both its 50-day and 200-day averages.
  - These are D2's and D2a's mechanical calls, from rows that cannot land until re-auth.
- **Geopolitical (this check's own producer role): no flag.**
  - **Resolution direction.** Brent's −$5.41 on S1 (12-11) clears the $5 size test in the resolution direction. But no qualifying resolution event exists: no ceasefire or settlement is in force, the blockade is not lifted, and Hormuz has not reopened. The House vote and the Israeli government change are not resolutions of the Gulf channel. A move with no qualifying development is a re-pricing, and the window rule does not create a candidate.
  - **Escalation direction.** The weekend mine strikes and the Israeli-port transit ban continue inside the open structure. `shock_overlay` reads `latent` (carried), and no new channel opened.
- **The AI-financing scare** is a market event, not one of the router's defined triggers.

## EQUITY-BREADTH OBSERVATION

**Value: 49.10 for 2026-12-11. The row is DEFERRED** (`events.regime_events`, `TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT`, in `…/breadth_regime_event.sql`).
- **Source.** Barchart `$S5TH` read "49.10 −1.79 (−3.52%) 12/11/26" and "Quote Overview for Fri, Dec 11th, 2026", fetched on Sunday 12-13.
- **Previous close.** 50.89, which equals the stored 12-10 value.
- **Settlement.** The page showed no intraday time stamp. It was read two days after the session closed, so it cannot be a pre-close snapshot.
- **Not an exact repeat. Single Barchart/EODData source.**
- **ChartRow** states "as of market close, Dec 11, 2026": 243 of 496 eligible (49%). Against its last recorded count (Dec 9, 283 of 496) that is −8.07pp, compared with −7.78pp on `$S5TH` over the same two sessions (gap 0.29), so it corroborates the direction.
- **MacroMicro (Sunday weekly re-probe):** HTTP 403, so Barchart stays primary.

## RECOMMENDED ACTIONS

- **Exit (B) IRTC** — convergence target hit: it closed 113.18 on 2026-12-11 (IBKR regular-session bar), through the $111 convergence target. This is a mechanical exit per Strategy.md.
- **Exit (B) NRIX** — invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release, 12-08 after the close). Carried from the 12-09 and 12-10 scans because the position is still open.
- **New entry (B) GME** — a 600M-share at-the-market offering, with proceeds possibly for a non-binding eBay bid, anchor 2026-12-10 (after close), −17.56% on 12-11. Full thesis construction required in a separate session.
- **New entry (B) FIZZ** — FQ2 FY27 EPS miss with an aluminum margin squeeze, first public in the 10-Q at 17:10 ET, anchor 2026-12-10 (after close), −11.16% on 12-11. Full thesis construction required.
- **New entry (B) CORT** — the FDA extended the relacorilant NDA review to 2027-03-17 (08:00 ET), anchor 2026-12-11 (pre-open), +7.97%. Full thesis construction required.

```yaml d1_actions
- action: exit
  ticker: IRTC
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "EXIT TRIGGERED (mechanical, convergence target): IRTC closed 113.18 on 2026-12-11 (IBKR regular-session daily bar; 108.84 on 12-10), at or through the $111 convergence target"
- action: exit
  ticker: NRIX
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "B:NRIX:2026-11-15 invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release 2026-12-08 after close); carried from the 12-09 and 12-10 D1 because the position is still open"
- action: thesis
  ticker: GME
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "600M-share at-the-market offering (8-K/424B5 2026-12-10 16:21-16:25 ET, after close), proceeds may fund a non-binding eBay bid; reaction 12-11 -17.56% (25.23 -> 20.80); 0 prior >=5% sessions"
- action: thesis
  ticker: FIZZ
  strategy: B
  qualifying_event_date: 2026-12-10
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "FQ2 FY27 EPS $0.36 vs ~$0.45, aluminum margin squeeze, first public via 10-Q 2026-12-10 17:10 ET (after close); reaction 12-11 -11.16% (39.61 -> 35.19); 0 prior >=5% sessions"
- action: thesis
  ticker: CORT
  strategy: B
  qualifying_event_date: 2026-12-11
  source_research_screen_id: "DEFERRED (BigQuery down): ops/spikes/bigquery-deauth-2026-12-13-d1-deferred/single_name_screen, entry_id assigned on landing"
  detail: "FDA extended the relacorilant NDA review 90 days to 2027-03-17 (Corcept, 2026-12-11 08:00 ET, pre-open); +7.97% (69.05 -> 74.55); 3 prior >=5% sessions (12-02, 12-09, 12-10)"
```
