2026-12

# Monthly Fundamental — Strategy Mapping and Activation Calls (M1b)

Routine: M1b strategy-mapping. Coverage period: regime scoring is the **November 2026** M1a output (`events.regime_events` scope `FUNDAMENTAL_AXIS`, `as_of_date = 2026-12-06`). Compiled 2026-12-06 (America/Denver), a Sunday, inline by OPS2 as a catch-up of the missed 2026-12-01 cycle, on the same day as M1a's completion.
fallback_suppression = FALSE

Cycle lineage: M1a completed on 2026-12-06 (`ops.run_log` M1a `completed`, run date 2026-12-06, hosted by OPS2), and `ops.sp_assert_deps('M1b', ['M1a'], 2026-12-06)` passed. The prior M1b cycle ran on 2026-11-01 against the October regime (`as_of_date = 2026-11-01`). Between the two cycles M1R wrote seven out-of-cycle snapshots (`as_of_date` 11-02, 11-05, 11-09, 11-16, 11-18, 11-22, 11-24): `shock_overlay` fell acute → latent on 11-05 and `risk_sentiment` moved neutral → stressed on 11-09 (back to neutral on 11-16, stressed again 11-18). `state.routine_catchup_window` = 35.67 days, under 1.5× a monthly lookback, so there are no widened-window sub-sections and no `CATCHUP` token.

**Inputs read:**
- `events.regime_events` scope `FUNDAMENTAL_AXIS`: `as_of_date = 2026-12-06` (this cycle) and `2026-11-24` / `2026-11-01` for the month-over-month comparison. This is M1a's strategy-blind scoring and the ONLY regime input.
- `events.regime_events` scope `TECHNICAL_SIGNAL` (as of 2026-12-04) and `STRATEGY_ACTIVATION`; `state.strategy_roster`; `state.shock_transmission_status`; `state.open_queue`; Strategy.md (router section and each strategy's activation rule); the prior `Monthly_Fundamental.md`.

`fallback_suppression = FALSE`: M1a's integrative row records that all five primary categories were retrieved. M1a recorded as absent rather than substituted: the official October CPI 12-month change (it does not exist — BLS gap), November CPI/PPI/retail (released after the run) and the compensatory cross-cycle analogue panel. The full mapping runs and divergence flags are computed.

---

## PART 1 — Echo of M1a regime scoring (November 2026)

The five axis assignments, reproduced verbatim from `events.regime_events` scope `FUNDAMENTAL_AXIS`, `as_of_date = 2026-12-06`. This is the only regime context downstream consumers and the divergence-review attacker receive.

| Axis | 2026-12-06 (this cycle) | 2026-11-24 (M1R) | 2026-11-01 (prior cycle) |
|------|------|------|------|
| growth_momentum | **stable** | stable | stable |
| inflation_trend | **reaccelerating** | reaccelerating | reaccelerating |
| policy_stance | **hawkish** | hawkish | hawkish |
| risk_sentiment | **neutral** | stressed | neutral |
| shock_overlay | **latent** | latent | acute |

### growth_momentum = stable

stable, UNCHANGED vs the 11-24 standing value. Output and surveys stayed firm: Q3 GDP second estimate 4.3% SAAR (from 3.4% advance; private domestic final sales 5.8%, BEA 11-25), ISM manufacturing 55.5 Oct / 55.4 Nov and services 54.5 Oct / 55.8 Nov (the Nov prints were released Dec 1 and Dec 3, December-published data), Oct retail control group +0.6% (headline +0.2%, 6.8% y/y), and FactSet Q4 EPS growth estimates rose to 29.5% with 85% of Q3 reporters beating. Against that, hiring stalled and activity breadth narrowed: November payrolls -6k with -78k of revisions (three-month average +47k; BLS, released Dec 4, December-published), October real PCE flat, October industrial production -0.4%, and the 11-25 Beige Book down to 8 of 12 Districts growing from 9. Firm output and profits offset by a stalling labor market reads as stable, not accelerating or decelerating; U-3 eased to 4.0% partly on lower participation (61.8%).

### inflation_trend = reaccelerating

reaccelerating, UNCHANGED vs the 11-24 standing value. BLS published NO 12-month change for October CPI headline or core (October 2025 indexes were never collected in the 2025 appropriations lapse), so no official CPI y/y exists for October and the unofficial gap estimates (JEC 4.02%/2.81%, EY 4.1%/2.8%) are NOT used as prints; the CPI read rests on m/m (headline +0.4%, core +0.3% for a third month, both above consensus) with the last official y/y at September 3.7%/2.6%, and the November CPI (due Dec 10) is not yet released. The 12-month measures that did publish rose again: PPI final demand 6.5% y/y (largest since Nov 2022, from 6.3%; core 5.0%), PCE 3.8% y/y and core PCE 3.3% (from 3.7% and about 3.1-3.2%), with gasoline CPI +37.4% y/y and the Beige Book reporting input costs still outpacing selling prices. Early counter-signals are recorded but do not yet reverse the trend: ISM prices eased (manufacturing 70.2, services 68.5 in Nov, the first sub-70 services reading in 5 months), Brent fell about 20% in November, and average hourly earnings slowed to 3.0% y/y.

### policy_stance = hawkish

hawkish, UNCHANGED vs the 11-24 standing value. No FOMC decision fell in November (next meeting Dec 8-9), but the Oct 27-28 minutes (released 11-18) say almost all participants judged further increases likely appropriate and a couple flagged more than 25bp, and Waller (50bp probably necessary), Logan (at least two more 25bp moves), Hammack, Cook and Jefferson all argued for further tightening; only Bowman stressed costs. CME FedWatch via secondary outlets priced the Dec 9 meeting at about 95.6% for +25bp and 4.4% for +50bp with 0% hold at the Dec 4 close, with futures implying about 4.50-4.75% by late 2027, above the September SEP 2027 median of 4.1%; the weak November payrolls trimmed 2027 hike pricing only at the margin.

### risk_sentiment = neutral

neutral, MOVED from stressed (11-24) to neutral. VIX (state.signal_marks_curated ^VIX) has closed in the NORMAL 15-25 band for six straight sessions since its last HIGH close of 28.29 on 11-25 (11-30 21.96, 12-03 18.46, 12-04 21.67), well off the 35.89 close of 11-20, and FRED HY OAS has narrowed to 3.48 (12-02/12-03) from 3.60 at the 11-30 month-end and about 3.68-3.77 near 11-25, close to the 3.44 October month-end, with IG OAS back to 0.93. November itself was stressed in character (S&P 500 -3.1%, its worst November since 2008 and third straight monthly loss; a near 9% drawdown 11-13..11-20 on AI-capex and financing doubts), but by month-end the index had recovered about 6.3% from its low, breadth sits at about 57% above the 200-day (small providers only), and the forward P/E is 17.5, so the current snapshot supports neither stressed nor risk-on.

### shock_overlay = latent

latent, UNCHANGED (no transition). STRUCTURE: the Gulf/Hormuz/Saudi oil-supply structure opened 2026-09-09 remains OPEN. SWEEP AND COVERAGE: the 11-24 rationale recorded no unswept session through 11-23, so this sweep's coverage starts 11-24 and runs through 12-06 (Sunday, run date); every day 11-24..12-06 has at least one dated source (Euronews, AP, JINSA, Critical Threats/ISW, Bloomberg, CBC, Reuters via Euronext, UKMTO/JMIC 118-120, Vanguard, Seatrade, Riviera, ABC, CNBC, Al Jazeera, Iran International, CENTCOM). Plateau-window sessions 11-20..11-23 were swept by the 11-24 record. No session is unswept, so no anchor candidate is admitted and no hold applies. NO QUALIFYING RESOLUTION EVENT: the US blockade was enforced through 12-06 (CENTCOM disabled M/T Fogas, 7 disabled and 166 redirected), attacks spread to the Fujairah, Khor Fakkan and Dibba anchorages 12-04..12-06, Trump said on 12-02 he was not seeking a deal, and Iranian 7-condition and two-day reopening plans and Qatari/Pakistani mediation remain proposals, not a settlement in force (criterion ii fails, per 2.4); no two-session Brent drop over $5 attributable to resolution (November's roughly 20% fall is attributed by wires to Gulf export recovery, the IEA surplus and US stock builds, not to any lifting or settlement). PENDING CANDIDATES RE-RULED, windows now complete, stored curated BZUSD (all January contract, no roll inside these windows): (13) 11-21 Khasab tankers (UKMTO-confirmed) and Bahrain waves: P 11-20 92.57 / S1 11-23 89.37 (-3.20) / S2 11-24 91.40 (-1.17), oil NOT met; (14) 11-22 Rabigh claim (still unconfirmed) and Chabahar incident (reclassified as blockade enforcement): same window, NOT met; (15) 11-23/24 IRGC claim of escorted tankers mined (uncorroborated per JMIC): off 11-23 the same window, NOT met; off 11-24 P 11-23 89.37 / S1 11-24 91.40 (+2.03) / S2 11-25 94.61, and under rule (d) the 11-25 session is credited to the separately dated Ras Tanura candidate because wires (Reuters/PVM) attribute it to that claim, so (15) is NOT met on S1. FX on the same dates under 2% (EURUSD 11-20 1.09679 to 11-24 1.09654; USDJPY 158.517 to 159.249, +0.46%). Trade-flow and spread criteria NOT met for (11)..(15): JMIC US-assisted transits rose (about 32/day 11-22..25 to 36/day 11-26..28) and Lloyd's List non-Iran transits rose 100 to 113 in 16-22 Nov, and the Markaz Gulf CDS widening (KSA 67.24 on 11-16 to 79.31 peak 11-26) is attributed by no source to the channel, with Bank Audi tying the mid-November bond moves to US Treasuries and EM CDS widening broadly 99 to 123. All three ruled NOT QUALIFYING. NEW CANDIDATES 11-24..12-06: Ras Tanura Houthi drone strike (Saudi reports 4 drones downed, ISW satellite plume likely a hit, damage unconfirmed), dated 11-24 (ISW intercepts) or 11-25 (Bloomberg/HNGN first-public), recorded both per dating rule (3). Off 11-24: P 11-23 89.37 / S1 11-24 91.40 / S2 11-25 94.61, move +5.24, single contract, MET. Off 11-25: P 11-24 91.40 / S1 11-25 94.61 (+3.21) / S2 11-27, where the stored series rolls January to February (stored 11-25 is January, 11-27 is February), so per rule (e) read on one contract from Goodman Macro settlements: January 91.40 / 94.61 / 95.44 (+4.04), February 88.78 / 90.64 / 90.84 (+2.06), NOT met. Per rule (c) the larger move (+5.24) is used, so Ras Tanura is RULED QUALIFYING, attributable to the named channel (new physical strike on Saudi export-refining capacity; Reuters/PVM name the claim, alongside pre-holiday short covering); it opens nothing (structure already open) and does not move the peak. Other candidates, NOT met on oil: 11-26 Jazan refinery strike (Saudi Energy Ministry confirmed): P 11-25 to S1 11-27 / S2 11-30 spans the roll, single contract January 94.61 / 95.44 / 95.66 (+1.05), February 90.64 / 90.84 / 90.44 (+0.20); the stored series has no 11-26 session (a January 11-26 settle near 96.6 is only implied by a reported -1.2% on 11-27, is not a cited settlement and is not used; it would not change any verdict). 11-27 LEADER hit (spans roll): January +1.05 max, February +0.20 max. 11-28 DORRA hit, 11-29 CENTCOM mine-laying drone boat destroyed and Liberia tanker hit, 11-30 Khamis Mushait strike: P 11-27 90.84 / S1 11-30 90.44 / S2 12-01 94.79 (+3.95, all February). 12-01 IRGC mine claims (US official: false) and Qalibaf threat: P 11-30 90.44 / S1 12-01 94.79 (+4.35) / S2 12-02 95.33 (+4.89), NOT met (FX 11-30..12-02 EURUSD -0.42%). 12-02 GLASGOW LNG tanker hit and Abqaiq/Khurais claim: P 12-01 94.79 / S1 95.33 (+0.54) / S2 12-03 92.94. 12-03 second drone boat (public 12-04): off 12-03 P 12-02 95.33 / S1 92.94 / S2 12-04 91.63, NOT met. PENDING, window INCOMPLETE: 12-04 F-16 loss and Fujairah/Dibba tanker hits (and the 12-04-public drone boat): P 12-03 92.94 / S1 12-04 91.63 (-1.31) / S2 12-07 not closed; 12-05 DESH VIRAAT and Fujairah anchorage hit, and 12-06 Fogas disabling, Khor Fakkan tanker hit and Al Faisaliah drone: P 12-04 91.63, S1 12-07 not closed. These are grade-neutral (structure already open, no re-based elevation to restart, and the re-base already fails on Ras Tanura). Other channels: Russia/Ukraine refinery strikes, Section 301 tariff proposals (11-25, not in effect), and AUD/NZD/EUR moves over 2% (attributed to Fed pricing, AI equity moves and a hung NZ election) show no dated qualifying event with a measured, attributed category-4 leg, so no other structure is open. MOST RECENT QUALIFYING EVENT: 2026-11-24 (alt 11-25), Ras Tanura (previously 2026-10-22). QUALIFYING RESOLUTION EVENT: none. TRIPLET (stored curated BZUSD): baseline 87.20 (60-session median ending 09-08, N=60, standing record, no re-base has fired) / peak 116.72 (10-23, max since 09-09) / current 91.63 (12-04, latest completed session, February contract). Elevation 29.52, midpoint 101.96; current is 10.33 BELOW the midpoint, so the price leg is NOT ELEVATED. PLATEAU RE-BASE NOT FIRED: window 11-20..12-04 (11-26 holiday, no stored row), N=10, median 92.10, band 87.50-96.71. Half (a) PASSES (min 89.37, max 95.33; read on the stored series as recorded, January 11-20..11-25 then February 11-27..12-04, roll gap unadjusted). Half (b) FAILS: the Ras Tanura qualifying event (11-24 or 11-25) lies inside the window under either date. Recorded alternative: had only the 11-25-dated window been admitted, half (b) would pass and the re-base would fire at 92.10; this is grade-neutral, since the price leg reads NOT ELEVATED either way (re-based elevation 0; standing 91.63 < 101.96). SOVEREIGN-SPREAD leg NOT ACTIVE: not measured for the scoring date (latest Markaz reading 11-30; no December reading found) and not attributed. Markaz 5y CDS 11-30 vs 11-16 (bp): KSA 75.59 vs 67.24, Qatar 48.85 vs 45.03, Abu Dhabi 38.83 vs 35.73, Dubai 67.57 vs 64.30, Bahrain 308.72 vs 289.10, Oman 86.43 vs 75.27; against: the widening peaked 11-26 alongside the Jazan and Ras Tanura strikes; for: no source attributes it to the channel and part of it was global. FX leg NOT ACTIVE: reference close 09-08 (EURUSD 1.1623, USDJPY 153.973, standing record) to current close 12-04 (FMP EOD EURUSD 1.0827, EUR -6.85%; USDJPY 160.658, JPY -4.16%). Both exceed 2%, but attribution fails: wires name Fed hike pricing, strong US data, 10-year yields near 5% and AI-led haven flows as the main drivers; oil is named only as a secondary factor on 12-01/12-02 (Reuters, OCBC), and the 11-30..12-02 EURUSD move it could account for is -0.42%, far under 2%, while Convera notes the dollar rose through November as Brent fell about 20%. The argument for activation is recorded for the next scorer. REVISABLE SERIES: stored closes used as recorded; no restatement of the 11-24 record's closes was observed. GRADE: structure open, no leg ELEVATED or ACTIVE -> latent. This is the rubric anchor, with no deviation and no hold. Next scoring: complete the 12-04/12-05/12-06 windows (S1 12-07 onward) and watch for any December Gulf CDS reading or a wire attributing the dollar move to the channel.

### Integrative summary

**stable growth + reaccelerating inflation + hawkish policy + neutral risk + latent shock.** Snapshot as of 2026-12-06 (covered month November 2026, plus December-published ISM, payrolls and market data through 12-04): stable growth + reaccelerating inflation + hawkish policy + neutral risk sentiment + latent shock overlay; one axis moved, risk sentiment from stressed to neutral as VIX returned to its 15-25 band and high-yield spreads retraced most of the mid-November widening. Firm output and surveys sit against a stalling labor market, pipeline inflation (PPI 6.5%, PCE 3.8% / core 3.3%) keeps a December hike near fully priced, and the Gulf supply structure stays open with no settlement while Brent at 91.63 sits below the 101.96 midpoint and the spread and FX legs are not attributed to the channel. fallback_suppression = FALSE: all five primary categories retrieved; the official October CPI 12-month change does not exist (BLS gap), and the compensatory cross-cycle analogue panel (input 6) is recorded absent.

---

## PART 2 — Activation calls and divergence flags

### Technical signal states used for divergence flagging

From `events.regime_events` scope `TECHNICAL_SIGNAL`, `as_of_date = 2026-12-04`, the latest written rows (the last completed session; 12-05/12-06 are a weekend). All four vocabulary keys are present and were computed mechanically; they were read here, not re-measured.

| Indicator | State | Measurement | As of |
|-----------|-------|-------------|-------|
| SPY Trend State | **NEUTRAL** | close 728.08 < 50d SMA 753.89; 50d > 200d SMA 734.65 (both windows full) | 2026-12-04 |
| VIX Regime | **NORMAL** | `^VIX` 21.67 | 2026-12-04 |
| Yield Curve Sustained Inversion Flag | **NOT-SUSTAINED** | 10Y 5.01 > 2Y 4.79, curve NORMAL (+0.22pp) | 2026-12-04 |
| Equity Breadth State | **HEALTHY** | 60.27% of S&P 500 above own 200d (D1 `TECHNICAL_INPUT`, Barchart `$S5TH`) | 2026-12-04 |

**Change on the technical plane since the last M1b cycle:** SPY moved UP → NEUTRAL (NEUTRAL since 2026-10-30), which turns A's technical line to DO-NOT-ACTIVATE. VIX left HIGH (35.89 close on 11-20) and is NORMAL again. B, C, D and E read ACTIVATE. A DOWN print would need the 50d to cross below the 200d, about 19 points away.

### Prior-call baseline for the FLIP/UNCHANGED comparison

- **(i) Prior M1b fundamental call:** the 2026-11-01 run (October regime, marker `2026-11`). FLIP tags below are on this post-reconciliation lineage.
- **(ii) Prior final activation state:** latest `STRATEGY_ACTIVATION` row per strategy, shown for M4's context only.

| Strategy | Prior M1b fundamental (post-recon) | Prior M1b RAW call | Current final activation state (latest `STRATEGY_ACTIVATION`) |
|----------|-----------------------------------|--------------------|--------------------------------------------------------|
| A | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE (`div-A-202611-1`, 2026-11-04) |
| B | DO-NOT-ACTIVATE (override-manufactured, `acute`) | ACTIVATE | DO-NOT-ACTIVATE — PENDING `div-B-202612-1` (D2 2026-12-06 held state) |
| C | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE | HYBRID ACTIVATE (FOMC-only) (`div-C-202611-1`, 2026-11-04) |
| D | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE (`div-D-202611-1`, 2026-11-04) |
| E | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE — PENDING `div-E-202612-1` (D2 2026-12-06 held state) |

`state.open_queue` carries two open `divergence-review` items (`div-B-202612-1`, `div-E-202612-1`, both due 2026-12-07, D2's measured-trigger rail) and one open `regime-refresh` item (`regime-refresh-20261206`). This routine does not drain any of them.

### Strategy A:
  Activation call: DO-NOT-ACTIVATE
  Reasoning: M1a's scoring is `stable growth + reaccelerating inflation + hawkish policy + neutral risk + latent shock`. A's question asks whether individual-stock catalysts are being rewarded, or whether macro factors overwhelm idiosyncratic narrative. Catalyst supply stayed exceptional: M1a records Q3 blended EPS growth of 32.9% with 85% of reporters beating, and Q4 estimates rising to 29.5%. The tape did not reward it. M1a's month summary is an AI-capex, financing and leadership-driven selloff that took the S&P 500 down nearly 9% from 11-13 to 11-20 and closed it −3.1%, its worst November since 2008. Returns sorted on a theme and on the rate path, with a December hike near fully priced on reaccelerating pipeline inflation (PPI 6.5%, PCE 3.8%, core 3.3%). That is the macro-dominated regime A's question describes. The case for ACTIVATE — risk sentiment back to neutral, breadth about 57–60%, a 6.3% rebound off the low — is recovery from a macro drawdown, not evidence that idiosyncratic narratives are being paid. Raw call: DO-NOT-ACTIVATE.
  Reconciliation override applied: no. No ACTIVATE to override. `shock_overlay = acute` fails (latent); `risk_sentiment = stressed` fails (neutral); `growth_momentum = decelerating AND policy_stance = hawkish` fails (growth stable).
  Technical signal for this strategy: DO-NOT-ACTIVATE (rule: SPY Trend State = UP AND Equity Breadth State = HEALTHY → SPY NEUTRAL fails; HEALTHY 60.27% passes)
  Divergence: NO (Tech DO-NOT-ACTIVATE / Fund DO-NOT-ACTIVATE)
  Prior call comparison: **UNCHANGED** (prior M1b fundamental: DO-NOT-ACTIVATE; prior raw: DO-NOT-ACTIVATE). No drain trigger for A's queue.

### Strategy B:
  Activation call: ACTIVATE
  Reasoning: B's question asks whether event reactions show measurable mean reversion at 2–8 week horizons, or whether reactions are fully informative. M1a's November record is close to a textbook overshoot-and-revert: a thematic AI-capex and financing selloff took the S&P 500 down nearly 9% in a week (11-13 to 11-20) and VIX to a 35.89 close, and within two weeks the index had recovered about 6.3% off its low while M1a scored risk sentiment back to neutral (VIX six straight closes in its normal band, high-yield spreads retracing toward October). Earnings fundamentals did not change across that round trip (Q3 +32.9% blended, Q4 estimates rising), so the move and its reversal were not information. The binding constraint last month — the `acute` shock override — no longer arms: M1a holds `shock_overlay = latent`, with Brent at 91.63 below the 101.96 midpoint and no spread or currency leg attributed to the channel. The counter-case, stated plainly: a hawkish rate path with reaccelerating pipeline inflation and a stalling labour market can make overshoots extend rather than revert, and high-yield spreads recovered far less than equities. That is a selection and sizing concern inside B's own rules, not a regime-level refutation of mean reversion. Raw call: ACTIVATE (unchanged raw call from last cycle).
  Reconciliation override applied: no. The `shock_overlay = acute` rule's precondition FAILS (M1a: `latent`), so the register row (`override_applies = TRUE`, DIRECTIONAL-LONG-BIASED) is inert this cycle. `risk_sentiment = stressed` fails (neutral) and names only A and D. No other rule names B. Post-reconciliation call: ACTIVATE.
  Technical signal for this strategy: ACTIVATE (rule: SPY Trend State ≠ DOWN AND VIX Regime ≠ HIGH → NEUTRAL passes; NORMAL 21.67 passes)
  Divergence: NO (Tech ACTIVATE / Fund ACTIVATE)
  Prior call comparison: **FLIP TO ACTIVATE** on the post-reconciliation lineage (DO-NOT-ACTIVATE → ACTIVATE). The raw call is UNCHANGED (ACTIVATE); the flip comes entirely from the `acute` override no longer arming. The current final state is a D2 held state pending `div-B-202612-1`; M4 reads this flip against that open review.

### Strategy C:
  Activation call: DO-NOT-ACTIVATE
  Reasoning: C's question asks whether the event-trading environment is functional, or whether the regime is dominated by macro shocks that override individual-catalyst dynamics. The oil shock has eased to `latent` — the structure is open but no market leg is pricing it — which removes last month's dominant shock channel. Two macro channels remain that re-price option surfaces through common factors rather than per-name catalysts: a hawkish rate path with a December hike near fully priced on reaccelerating pipeline inflation, and the AI-capex and financing theme that drove November's near-9% drawdown and VIX spike to 35.89. Single-name event dispersion in that tape compressed toward those factors, which degrades the clean idiosyncratic implied-vol pricing C's directional theses need. The improvement is real (shock latent, risk neutral), but one month of recovery after a macro-driven drawdown is not yet a functional event-trading environment. Per the immutable format the call is binary: DO-NOT-ACTIVATE. The FOMC-only carve-out is a review-resolved scope decision, not an M1b output, and remains in force for the 2026-12-09 FOMC.
  Reconciliation override applied: no. No ACTIVATE to override; the `acute` rule's precondition fails (latent). No C-specific rule exists.
  Technical signal for this strategy: ACTIVATE (rule: SPY Trend State ≠ DOWN → NEUTRAL passes)
  Divergence: **YES** (Tech ACTIVATE / Fund DO-NOT-ACTIVATE)
  Prior call comparison: **UNCHANGED** (prior M1b fundamental: DO-NOT-ACTIVATE; prior raw: DO-NOT-ACTIVATE). The HYBRID ACTIVATE (FOMC-only) final state is not re-issued here.

### Strategy D:
  Activation call: DO-NOT-ACTIVATE
  Reasoning: D's question asks whether multi-year equity theses can plausibly play out, or whether structural headwinds argue against initiating new long-horizon positions. M1a's November scoring keeps the configuration that compresses multi-year theses: inflation `reaccelerating` (PPI 6.5% y/y, PCE 3.8%, core PCE 3.3%) under a `hawkish` Fed that is about to hike again, with futures pricing a path above the September median through 2027. The demand side softened further — November payrolls −6k with −78k of revisions, real consumption flat — while output stayed firm (Q3 GDP revised to 4.3%). M1a also records that November's selloff was driven by AI-capex financing and leadership doubts, which bears directly on the thematic-participation mechanism several long-horizon theses use; one month does not establish secular theme disruption, but it is a headwind, not a tailwind. The counter-case: the shock eased to `latent`, risk sentiment returned to neutral, valuations compressed (forward P/E 17.5), and earnings growth is at a record. Raw call: DO-NOT-ACTIVATE.
  Reconciliation override applied: no (no ACTIVATE to override). D's own rule `inflation_trend = reaccelerating AND policy_stance = hawkish` is precondition-SATISFIED for the second consecutive month and would override an ACTIVATE, so D's post-reconciliation DNA does not depend on the raw judgement. `shock_overlay = acute` fails (latent); `risk_sentiment = stressed` fails (neutral).
  Technical signal for this strategy: ACTIVATE (rule: (SPY Trend State = UP OR NEUTRAL) AND Yield Curve Sustained Inversion Flag = NOT-SUSTAINED → NEUTRAL passes; NOT-SUSTAINED passes)
  Divergence: **YES** (Tech ACTIVATE / Fund DO-NOT-ACTIVATE)
  Prior call comparison: **UNCHANGED** (prior M1b fundamental: DO-NOT-ACTIVATE; prior raw: DO-NOT-ACTIVATE). Router deactivation does not force exits: open D positions run to their normal thesis-invalidation or exit conditions; the constraint applies to new D entries only.

### Strategy E:
  Activation call: DO-NOT-ACTIVATE
  Reasoning: E's question asks whether the sector-rotation environment is conducive to within-industry-group mean reversion, or whether macro forces dominate intra-sector dynamics. The regime moved in E's favour on two axes: the shock eased to `latent` and risk sentiment returned to neutral, so the oil-sensitivity factor that sorted names inside groups last month is no longer being priced and the volatility extremes that break pair mechanics have passed. The case against still rests on within-group common factors that M1a records as live and unresolved. November's drawdown was an AI-capex, financing and leadership-driven theme that separates capex-exposed names from their group peers for thematic reasons, and M1a gives no sign it has resolved — it scores the selloff as partly repaired, with credit recovering far less than equities. A hawkish path into a near-certain December hike adds a rate-sensitivity factor on top. Divergence produced by a live theme factor is not the narrative-led mean reversion E's mechanism harvests, and E's beta adjustment nets market beta, not these within-group factors. Raw call: DO-NOT-ACTIVATE, marginal; the latent shock and neutral risk are the evidence to re-test once the theme factor settles.
  Reconciliation override applied: no. No ACTIVATE to override. The `acute` rule's precondition fails (latent), so the Rev 53 register row (`override_applies = TRUE`, `binds: class SPREAD`) is inert this cycle; an ACTIVATE would NOT have been overridden.
  Technical signal for this strategy: ACTIVATE (rule: SPY Trend State ≠ DOWN AND VIX Regime ≠ HIGH AND Breadth State = HEALTHY → NEUTRAL passes; NORMAL 21.67 passes; HEALTHY 60.27% passes)
  Divergence: **YES** (Tech ACTIVATE / Fund DO-NOT-ACTIVATE)
  Prior call comparison: **UNCHANGED** (prior M1b fundamental: DO-NOT-ACTIVATE; prior raw: DO-NOT-ACTIVATE).

---

## Reconciliation overrides applied

Checked mechanically AFTER step 1, per the M1a/M1b reconciliation rules (slice `02_regime_router.md`) and the Shock Transmission Register. `state.shock_transmission_status` was read once, after step 1. A rule fires only when its regime precondition holds AND M1b's raw call is ACTIVATE. Overrides are one-directional: ACTIVATE → DO-NOT-ACTIVATE only.

**Register read (`state.shock_transmission_status`).**

| Strategy | `transmission_class` | `override_applies` | `basis` | Measured legs |
|----------|----------------------|--------------------|---------|---------------|
| A | DIRECTIONAL-LONG | TRUE | binds: class DIRECTIONAL-LONG | — (no gate) |
| B | DIRECTIONAL-LONG-BIASED | TRUE | binds: class DIRECTIONAL-LONG-BIASED | — (no gate) |
| C | DEFINED-RISK | TRUE | binds: class DEFINED-RISK | — (no gate) |
| D | DIRECTIONAL-LONG | TRUE | binds: class DIRECTIONAL-LONG | — (no gate) |
| E | SPREAD (Rev 53) | TRUE | binds: class SPREAD | no gate; the view reports `e_corr_median_60d` 0.6937, `e_corr_share_60d_ge_080` 0.254, `measurement_as_of` 2026-10-30 (M2's 2026-11 row; this cycle's M2 is in progress) |

Every roster strategy returned a row, so no fail-closed substitution was needed. **No EXEMPTION lines this cycle** — and none is needed, because the `acute` rule's precondition fails for every strategy.

| Rule | M1a axis values (`as_of_date = 2026-12-06`) | Strategy targeted | M1b raw call | Override applied? |
|------|---------------------------|-------------------|--------------|-------------------|
| `shock_overlay = acute` → override ACTIVATE → DNA where `override_applies` | shock_overlay = `latent` ✘ | A, B, C, D, E | A DNA / **B ACTIVATE** / C DNA / D DNA / E DNA | NO: the precondition fails. It fired on B last cycle; it does not arm this cycle. |
| `risk_sentiment = stressed` → override A or D ACTIVATE → DNA | risk_sentiment = `neutral` ✘ | A, D | A DNA / D DNA | NO: the precondition fails. |
| `growth_momentum = decelerating AND policy_stance = hawkish` → override A ACTIVATE → DNA | growth `stable` ✘, policy `hawkish` ✔ | A | A DNA | NO: the precondition fails (third consecutive month). |
| `inflation_trend = reaccelerating AND policy_stance = hawkish` → override D ACTIVATE → DNA | inflation **`reaccelerating`** ✔, policy **`hawkish`** ✔ | D | D DNA | NO: precondition SATISFIED (second consecutive month) but inert, because D's raw call is DNA. |

**No override fired this cycle.** The one change in the precondition picture is that the `acute` trigger disarmed (M1a: `latent`), which is what turns B's raw ACTIVATE into a post-reconciliation ACTIVATE.

**Net effect: one roster strategy is fundamentally ACTIVATE (B) for the first time in five months; A, C, D and E are DO-NOT-ACTIVATE on raw reasoning.** D's DNA is also backed by its own armed rule.

---

## Divergence flags (post-reconciliation, per-strategy)

| Strategy | Technical | Fundamental (post-reconciliation) | Divergence | Downstream action (M4) |
|----------|-----------|-----------------------------------|------------|------------------------|
| A | DO-NOT-ACTIVATE | DO-NOT-ACTIVATE | NO | None. Planes agree (SPY NEUTRAL fails A's technical rule). |
| B | ACTIVATE | ACTIVATE | NO | **FLIP TO ACTIVATE** on the fundamental lineage, with the planes agreeing. B's current final state is the D2 held state `DO-NOT-ACTIVATE — PENDING div-B-202612-1` (due 2026-12-07); M4 reads this flip against that open review rather than duplicating it. The flip rests on the `acute` override no longer arming, not on a changed raw judgement. |
| C | ACTIVATE | DO-NOT-ACTIVATE | **YES** | Queue `divergence-review` (C). The HYBRID ACTIVATE (FOMC-only) state stays operative; the 2026-12-09 FOMC is its live carve-out event. |
| D | ACTIVATE | DO-NOT-ACTIVATE | **YES** | Queue `divergence-review` (D). The prior final state DNA stays operative; open D positions run to normal exits either way. D's own `reaccelerating + hawkish` rule is armed for the second month, so a review that overturned the raw reasoning would still face it. |
| E | ACTIVATE | DO-NOT-ACTIVATE | **YES** | Queue the standing monthly `divergence-review` (E), or fold it into the open `div-E-202612-1` (due 2026-12-07) if M4's de-duplication rule says so. The current final state is a D2 held state. Unlike last cycle, the register would NOT override an ACTIVATE (the `acute` precondition fails), so the review turns on E's raw reasoning alone. |

**THREE divergences for M4 to queue as `divergence-review` entries (`events.queue_events`, queue `PENDING_REVIEW`): C, D and E**, all in the same direction (Tech ACTIVATE / Fund DO-NOT-ACTIVATE). Down from five last cycle: A's dissolved on the technical plane (SPY NEUTRAL), and B's dissolved on the fundamental plane (the `acute` override disarmed).

**Common-cause warning for M4 and for the reviews.** These divergences are not independent. C, D and E all rest their raw DNA on overlapping macro facts from M1a: the unresolved AI-capex and financing theme behind November's drawdown, and a hawkish rate path into a near-certain December hike on reaccelerating pipeline inflation. Do NOT read concurrent same-direction verdicts as independent confirmations; carry this note into every queue entry.

---

## Routine-end notes

- **Hosting.** This cycle was executed inline by OPS2 on 2026-12-06 (catch-up of `M1b|2026-12-01`; the 12-01 cron produced no run), under M1b's own slice and gates: the same-day guard read 0, and `ops.sp_assert_deps('M1b', ['M1a'], 2026-12-06)` passed on M1a's 2026-12-06 completion.
- **Output format.** Activation call / Reasoning / Reconciliation override applied / Technical signal / Divergence are populated for all five roster strategies. A–E were enumerated from `state.strategy_roster`: all five `ADOPTED` and `is_active`; F, G, H and I are `REJECTED` and receive no call; there are no SHADOW or PAPER members. Each reasoning block is within the 300-word cap and references only M1a's regime scoring.
- **No router state changes are applied by this routine.** M1b writes no `STRATEGY_ACTIVATION` rows. M4 reads this PART 2 verbatim: (a) the B FLIP TO ACTIVATE, read against the open `div-B-202612-1`; (b) divergence reviews for C, D and E; (c) carry the existing final states as operative until each review completes.
- **Marker:** the first line is `2026-12`, the CURRENT month.
- **Technical-plane freshness verified:** all four keys carry `as_of_date = 2026-12-04`, the latest completed session.
- **Read-scope discipline confirmed.** M1b's regime view is exactly M1a's `FUNDAMENTAL_AXIS` rows for `as_of_date = 2026-12-06`; no macro, policy, earnings or geopolitical source was consulted for this mapping, and no market-data call was made.
- **Metered spend: ZERO.** No Parallel, FMP or HF call was made for M1b; no `ops.web_calls` rows are owed.
