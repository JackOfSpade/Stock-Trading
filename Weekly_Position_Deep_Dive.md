2026-W49

# W3 — Open-Position Deep-Dive (Strategies A, B, C, E)

**Run:** Sunday 2026-12-06. **Evidence window:** 2026-11-22 09:17 UTC (W3's last `completed` row) to 2026-12-06 ~10:30 UTC, **covering 2026-W48–W49**.

`state.routine_catchup_window` gives `window_days = 13.99` and `never_completed` FALSE. W3 did not run on 2026-11-29 because of the fleet blackout described below, so this file covers both weeks. Nothing durably recorded in W48 is re-emitted.

**NO `WEEKLY-THESIS-ACTION` FLAG.** No position has a cumulative, slow-burn completion or invalidation finding.

**Recommendations:**
- 13 tranches are **hold**.
- 1 tranche is **further research**: MCY.
- Last cycle's three further-research names (ANDE, NRIX, RVMD) were handed to D2 checkpoints on 11-23, which resolved them HOLD. This run moves them to hold; see each section.

---

## HEADLINE: the daily sweep has been dark for eight sessions, and this file is the only position review since 11-24

**The gap.**
- D1 last covered the book on **2026-11-24**.
- On 11-25, D1, D2a, D2, D3 and SL3 halted at pre-flight because the IBKR connector refused its sign-in. The open criticals for this are `9719db60` and `05a17c63`.
- From 11-26 to 12-05, `state.fleet_blackout_days` lists every expected routine as silent (11-29, 11-30, 12-01, 12-02 and 12-03). The run log shows nothing but a marker backfill and the fire drills.
- **Sessions with no D1 coverage:** 11-25, 11-27 (half day), 11-30, 12-01, 12-02, 12-03 and 12-04.

**What this file does about the gap.**
- It treats everything from 11-25 onward as **evidence handed forward to D1**, not as decisions.
- Per step 6, it does not test convergence targets, the 2027-01-15 time exit, or any other mechanical exit. D1's connector sweep is still the only detector for those, and D2 the only converter.
- The closes tables below are printed as evidence only.
- Where a review-trigger price level in an entry's invalidation list was crossed during the dark sessions, the crossing is stated factually for D1 to adjudicate on its first run back (MCY criterion 5; ANDE criterion 5 still crossed).

**Price sources.**
- `state.signal_marks_curated` stops at 2026-11-24: D2a has not ingested since. So 11-25 to 12-04 closes are **externally sourced**, from IBKR `get_price_history` daily bars. That is the sanctioned off-warehouse leg of the MEASURE-FROM-THE-GOVERNING-SURFACE rule.
- **The IBKR connector answered every bar request in this session.** That is evidence for whoever clears the open connector criticals. W3 does not resolve them: connector alerts are never cleared by a BigQuery probe, and this is not W3's surface.
- Warehouse values for 11-20 to 11-24 were used where held, and the external sources agree with them on every date checked (SPY, ^VIX, BZUSD, and D1's recorded closes).

**Already recorded elsewhere; not re-filed here.** The blackout is recorded by W1's `routine_run_warning` `712b85cb` and by the `period_missed` alerts `2ec39933` and `c685a93e`.

---

## THE BOOK, RE-ESTABLISHED

**What `state.current_positions` shows (read 2026-12-06):**
- **14 open Strategy B tranches**, all entered 2026-11-16 (position keys `B:<T>:2026-11-15`). Each has a 60-day timeline to 2027-01-15.
- **0 A, 0 C and 0 E positions.**
- D's open tranches (AMZN, DIS, GEV, GOOGL, ISRG, RTX, TSM, UBER) are `review_cadence: long_horizon`, so they are M3's, not W3's.

**Roster (`state.strategy_roster`):** A–E are ADOPTED and active; F–I are REJECTED. The in-scope set is the roster's `review_cadence: reactive` members: A, B, C and E.

**Prices at the 12-04 close.**
- Closes are from IBKR daily bars, and cost per share is `cost_basis / shares`, including commission.
- The window low is the lowest close between 11-20 and 12-04.

| Ticker | Cost/sh | 11-24 close | 12-04 close | vs cost | Window low close (date) |
|---|---|---|---|---|---|
| ANDE | 55.42 | 43.48 | 44.20 | −20.2% | 42.62 (11-25) |
| ARQT | 28.20 | 29.03 | 29.86 | +5.9% | 27.66 (11-23)¹ |
| DDOG | 182.64 | 165.38 | 186.54 | +2.1% | 157.37 (11-20) |
| ECG | 82.75 | 78.55 | 88.40 | +6.8% | 76.59 (11-20) |
| EXPE | 256.97 | 239.26 | 258.23 | +0.5% | 234.96 (11-20) |
| IRTC | 91.40 | 99.48 | 101.00 | +10.5% | 96.70 (12-01)² |
| MCY | 87.58 | 83.39 | 78.63 | −10.2% | 78.36 (12-03) |
| MTRN | 194.81 | 186.99 | 209.46 | +7.5% | 182.47 (11-20) |
| NRIX | 15.37 | 14.69 | 15.25 | −0.8% | 13.70 (11-23)¹ |
| RELY | 22.38 | 21.46 | 24.17 | +8.0% | 19.83 (11-20) |
| ROK | 394.18 | 381.83 | 402.62 | +2.1% | 361.93 (11-20) |
| RVMD | 172.27 | 181.17 | 187.32 | +8.7% | 168.19 (11-23)² |
| SM | 32.41 | 28.76 | 29.60 | −8.7% | 28.11 (11-23) |
| SYY | 78.22 | 80.22 | 83.38 | +6.6% | 78.17 (11-20) |

¹ IBKR returned bars from 11-23 only for these names. W47 recorded 11-20 closes of 26.36 (ARQT) and 12.85 (NRIX), which this run did not re-measure.
² The 11-20 close was not retrieved.

**Book shape.**
- 10 of 14 tranches are above cost at 12-04, against 2 of 14 at W47.
- The three losers are ANDE, MCY and SM. All three have drifted with **no company-specific negative disclosure** found in the window. Each entry lists that case as non-exit-triggering ("adverse mark-to-market without news").

---

## PER-POSITION REVIEW — Strategy B (14)

**Method.**
- **D1 coverage:** D1 and D2 records since W3's last completion are taken as evidence already detected:
  - the 11-22, 11-23 and 11-24 add-candidate reviews (`df1aff29`, `c3c0ebcc`, `9611b651`);
  - the 11-23 D2 research-deferral checkpoints, ANDE `09c9e42e`, NRIX `aef9191c` and RVMD `cab361f7`, all HOLD;
  - W4's W47 handoff `937d8042`.
- **New work this run:**
  - the seven D1-dark sessions;
  - slow-burn peer, analyst and filing evidence over both weeks;
  - December investor-conference commentary (UBS, Evercore, Citi, Piper Sandler).
- **Who did the research:** four Sonnet sub-agents with disjoint ticker sets, plus one orchestrator check on the CMS fee schedule for IRTC.
- **Source grades:** CONFIRMED means an issuer, SEC, regulator or Federal Register page. SECONDARY means a wire, transcript aggregator or data aggregator. UNCONFIRMED means a claim by an interested party.

### MCY — **FURTHER RESEARCH** (review-trigger level crossed during the D1 blackout)

- **Thesis:** the post-Q3 sell-off on wildfire and rate worries over-discounted a Positive-outlook insurer.
- **Slow-burn tape:**
  - The stock drifted from 83.39 (11-24) to **78.36 on 12-03 and 78.63 on 12-04**, on 79.6k and 68.8k shares. Recent heavier days were 100k or more (11-20: 109.7k; 12-01: 118.0k).
  - It also closed below the 11-06 low of 81.78 on 11-30 (81.23).
  - MarketBeat ran 52-week-low headlines on 11-20 and 11-30 (SECONDARY).
- **No company-specific negative disclosure found:**
  - Q3 10-Q (11-03, CONFIRMED): net Palisades/Eaton losses $456.4M, up $76M year to date. Eaton subrogation recoverable $562M, about 55% of ultimate. Q3 adverse development about $4M.
  - **SCE Eaton program (press release 11-24, CONFIRMED):** about $700M paid to nearly 5,000 claimants, over 80% of offers accepted, deadline extended to 12-31, first bellwether trial in March. Nothing moves Mercury's 55% recovery assumption.
  - **California DOI:** the 6.9% homeowners increase has been effective since July. The ~5.7% auto filing (for July 2027) is pending, with no cut or rejection.
  - **Ratings:** Fitch BBB with outlook Positive (since 8-21). No AM Best action.
  - **Analysts:** Raymond James Strong Buy at $100 (11-09). The other "downgrades" are quant or rating-service changes (Zacks, Wall Street Zen, Weiss to Hold), not broker actions.
  - A director bought 750 shares on 11-06. The dividend of $0.3175 is intact.
- **Criteria:**

  | # | Status |
  |---|---|
  | (1) Adverse Palisades/Eaton development > ~$100M, or reserve strengthening | Not met. No 8-K or disclosure since the 10-Q |
  | (2) DOI rejection/cut or FAIR-plan hit | Not met |
  | (3) 10-yr > 5.5%, or duration extension / mark 8-K | Not met. The 10-yr was about 5.02% at the 12-04 close (CNBC, SECONDARY) and above 5% earlier in the week. That is the closest it has been, but under the line |
  | (4) Dividend cut, raise, or rating downgrade | Not met |
  | (5) Close below $79 (below the 11-06 low on volume) = review trigger | **Level crossed on 12-03 and 12-04 closes.** Both sessions were in the D1 blackout, so D1 has never seen them. The "on volume" leg is doubtful, because both days were below recent turnover. **Handed to D1**, which owns review-trigger adjudication, on its first run back |

- **Recommendation: further research.** This is not a weekly-thesis-action: criteria 1–4 are intact, and criterion 5 is a price-level review trigger that D1 owns. Gaps:
  1. Whether the ~6% slide since 11-24 is Mercury-specific or a California P&C / rate-sensitive group move. This needs a peer tape (ALL, TRV, PGR, KMPR) for 11-24 to 12-04, which was not retrieved.
  2. Whether a primary-source catalyst exists that the aggregator sweep missed. An EDGAR full-text check for Mercury filings since 11-03 is the cheapest way to close this.
  3. The rate leg: with the 10-yr near 5% and a FOMC hike about 96% priced for 12-09 (see Macro), criterion 3's 5.5% line is the one to watch.

### ANDE — HOLD (was further research; D2 checkpoint 11-23 resolved HOLD; review trigger still crossed)

- **Thesis:** an acquirer M&A financing overhang. The Harvestone ethanol plants cost about $915M, debt-funded.
- **Tape:**
  - A new post-event low of **42.62 on 11-25**, on 209.8k shares, a D1-dark session.
  - It then stabilised in a 42.7–45.0 range and closed **44.20 on 12-04**, −20.2% against cost.
  - **Criterion 5 (close below $52 on volume = review trigger) is still crossed.** It has been since 11-18, and D2 reviewed it on 11-23. Nothing new to hand forward except the 11-25 low.
- **Closing W47's three gaps:**
  1. **Crush margin.** No board-crush quote was found. NDSU/USDA Iowa data dated 11-17 (SECONDARY) show about $0.50/gal over operating costs, matching D2's derived figure. Chicago ethanol fell 5.6% on 11-24, CME ethanol was $1.6575 on 11-30, and D6 RINs fell from $1.85 to $1.62. Corn at about $4.40 and gas at about $3.38 keep costs supportive. **This softened but has not collapsed. The ~$0.10/gal sustained floor in criterion 4 is not in view, though post-11-24 margins are unverified.**
  2. **EDGAR.** **There is no 8-K since 11-06** (CONFIRMED, from the EDGAR-derived profile dated 12-04). Financing is unchanged: $615M term debt plus a $300M revolver, committed by U.S. Bank and Farm Credit Mid-America. Close is expected Q4 2026 or early Q1 2027, with an outside date of 2027-11-03.
  3. **Sell-side.** No broker cut. Consensus is about $95 from 5 analysts, range $90–110 (SECONDARY). The only move was Weiss, a quant service, from Buy to Hold on 11-20.
- **Slow-burn policy watch (criterion 3):**
  - The EPA comment period on reallocating 770M RINs closed 12-04. Both options fully reallocate, which favours ethanol.
  - A **Louisiana push for RFS relief** is reported (Agri-Pulse headline, SECONDARY, not opened). Criterion 3 names "EPA RFS 2027 relief granted to Louisiana/Alabama". A request is not a grant, so this is **not met, but it is the live item.**
  - No Treasury or Congress action on 45Z/45Q.
- **Criteria:** 1 not met; 2 not met; 3 not met (Louisiana request pending); 4 not met on the evidence, with post-11-24 margins unverified; 5 met as a review trigger and D2-reviewed on 11-23.
- **Recommendation: hold.** W47's gaps are closed or narrowed and D2 resolved the review on evidence that nothing since contradicts. The 11-25 low on 2× volume is the one data point D1 has not seen.

### NRIX — HOLD (was further research; D2 checkpoint 11-23 resolved HOLD)

- **Thesis:** Sanofi's termination of SAR448272 on a nonclinical finding was over-punished. Cash is about $1.1B and the runway runs into 2H 2029.
- **Tape:** recovered from 13.70 (11-23) to **15.25 (12-04)**, −0.8% against cost. The 12-04 intraday high was 15.61.
- **Evidence:**
  - At Piper Sandler on 12-02 (SECONDARY transcript), the CFO said Nurix is "still working with them to better understand all the reasons… the data". **Nurix still does not have Sanofi's tox data.** Leerink saw no negative class read-through.
  - **ASH abstract** (CONFIRMED, ASH program page): 85.2% ORR in 61 evaluable patients, median follow-up 13.2 months, 18-month PFS event-free rate 52.9%. Grade ≥3 TEAEs were 53.2%, 26.6% of them treatment-related. This is the same dataset as the 11-05 release. The presentation is around 12-13 (date UNCONFIRMED).
  - The Roche collaboration is intact. Two pivotal CLL trials are enrolling.
  - **Analysts:** Oppenheimer Buy at $32 (11-25), RBC Buy at $35 (12-01) and Truist Buy (12-04). No cuts (SECONDARY).
  - The five 11-16 13G/A filers are still unidentified. This is a residual gap of low weight now that the tape has recovered.
- **Criteria:** 1 not met but unresolved, because the tox content is still undisclosed; 2 not met; 3 untested until the ASH poster; 4 not met.
- **Recommendation: hold.** The information gap that decides criterion 1 (Sanofi's tox report) is outside anyone's reach until Nurix discloses it. ASH, around 12-12 to 12-15, is single-day and D1 owns it.

### RVMD — HOLD (was further research; D2 checkpoint 11-23 resolved HOLD)

- **Thesis:** the post-Q3 launch-trajectory scare over-discounted the Rasonque launch.
- **Tape:** 168.19 (11-23) to **187.32 (12-04)**, +8.7% against cost.
- **ERAS-0015 readthrough (criterion 2, W47's gap 1, all SECONDARY):**
  - Sell-side split. Jefferies: "could be advantageous" in G12D/V. TD Cowen: "fail to meaningfully differentiate". Leerink: needs more sample and follow-up. RBC: a possible future competitor.
  - At Evercore on 12-01, Erasca reiterated a 1L PDAC Phase 3 in 1H 2027.
  - **It is still Phase 1, cross-trial, and not a "compelling" competitor dataset on the sell-side's own reading. Not met, marginally closer.**
- **Q4 consensus (W47's gap 2):**
  - Individual broker estimates (SECONDARY): Truist $287M, Leerink about $440M, RBC $426M, TD Cowen $460M, Evercore about $500M, Jefferies $527M.
  - D2 recorded consensus at $406M on 11-23.
  - **Criterion 4's "consensus Q4 below ~$350M" is not met.** Truist alone is below it.
- **Q4 disclosure (W47's gap 3):** no plan to pre-announce was found, so criterion 1 is likely unmeasurable before 2027-01-15. This is unchanged.
- **Supportive:**
  - Commercial availability in Germany and Austria on 12-04 (CONFIRMED).
  - Target moves: Goldman raised $267→$285 (11-23), LifeSci raised $315→$338 (12-04), and RBC $321, TD Cowen $270 and BofA $274 were maintained. Bernstein reiterated Hold at $179 (11-30). There are no cuts (SECONDARY).
  - Payer coverage is still reported as over 90% of covered lives reimbursed.
- **Criteria:** 1 not met, likely unobservable in-window; 2 not met, marginally closer; 3 not met; 4 not met; 5 not met.
- **Recommendation: hold.** The residual gap is weekly Rasonque Rx data, which no free source provides.

### DDOG — HOLD

- **Thesis:** the overhang from the largest AI customer's usage cut was over-discounted.
- **Tape:** 157.37 (11-20) to **186.54 (12-04)**, +2.1% against cost. The 12-03 close of 190.53 was the window high.
- **Company (UBS conference, 12-01, SECONDARY):**
  - Growth outside the largest customer is holding in the mid-30s; non-AI growth is in the high 20s.
  - This repeats the Q3 framing and is not new disclosure.
  - The CTO sold 44,410 shares on 11-23 under a 10b5-1 plan. Criterion 3 names CEO/CFO departure, so this does not apply.
- **Criterion 2 — the slow-burn item:**
  - FT (12-01): OpenAI cut its raise to up to $20B at a $1.25T valuation, from $30B at $1.4T or more.
  - The Information (12-01/02): 2026 cash burn about $45B against a $25B plan, but over $100B of cash on hand at the end of Q3.
  - WSJ (12-03/04): OpenAI's annualised revenue was flat at about $50B, about 20% short of its Q4 target. AI names sold off on 12-04; DDOG fell 2.1%.
  - All SECONDARY.
  - **No named AI-native customer has cut usage, and no lab has cut capex. Narrative moved closer; the criterion is not met.**
- **Peers:**
  - Snowflake 8-K (12-02, CONFIRMED): product revenue +45%, a fourth straight quarter of acceleration, and a raised guide.
  - Dynatrace at UBS: slightly light on deal timing, a CFO change, and no price war.
  - AWS re:Invent added CloudWatch features (bundled competition, no pricing action).
- **Criteria:** 1 not met; 2 not met but closer on narrative; 3 not met, as peers are accelerating.
- **Recommendation: hold.** Watch item: one named AI-lab usage or contract cut would engage criterion 2. D1 detects that on the day.

### ECG — HOLD

- **Thesis:** the de-rating on data-center moratorium headlines over-discounted Everus's backlog.
- **Tape:** 76.59 (11-20) to **88.40 (12-04)**, +6.8% against cost. The 11-25 intraday low was 73.02, so the 70.44 review level was not touched.
- **Policy (criterion 2, slow-burn, all SECONDARY):**
  - Texas lifted its environmental permit pause by 11-17.
  - Governors-elect in TX (Hinojosa), GA (Bottoms) and OH (Acton) have pledged pauses or moratoria on new permits. Hinojosa has acknowledged she cannot stop projects already under construction.
  - Local actions: Bulloch County, GA extended its moratorium to June 2027; Denton, TX passed a 90-day pause.
  - DBS (11-20) expects new state approvals to freeze from January 2027.
  - **No statewide freeze reaching already-permitted or under-construction projects exists, and no federal bill has advanced.** The inaugurations and executive orders from January are the slow-burn watch.
- **Capex (criterion 3, SECONDARY):**
  - No hyperscaler or Nvidia 2027 pull-back has been announced. Moody's (12-01) projects over $1T of 2027 capex.
  - TrendForce (12-04) cut its 2027 GPU shipment growth forecast to about 30%.
  - OpenAI's financing stress is as described under DDOG.
- **Company:** no 8-K and no guidance change. FY26 guidance is $5.0–5.1B revenue and $485–495M EBITDA. An unexplained 1.23M-share day on 11-30 came on a +2.8% move.
- **Criteria:** 1 not met; 2 not met (watch January executive orders); 3 not met (narrative mixed); 4 not crossed; 5 not met.
- **Recommendation: hold.**

### MTRN — HOLD

- **Tape:** 182.47 (11-20) to **209.46 (12-04)**, +7.5% against cost.
- **8-K, 12-04 (CONFIRMED, Item 5.02):** the General Counsel retires effective 12-07 and has a named successor. This is not a criterion event.
- **Export controls (criterion 2):**
  - The BIS interim final rule on remote access to advanced semiconductors took effect 11-19 (Federal Register, CONFIRMED). It covers chips, compute access and foundry orders, and nothing found reaches materials suppliers.
  - TSMC has reportedly paused some Chinese ≤16nm orders (SECONDARY).
  - **The rule is not a materials-demand hit on the evidence. Watch item.**
- **No customer capex or wafer-start cut.** SEMI shows equipment spending +14% for 2027 (SECONDARY). No analyst action since KeyBanc's target cut to $232 (Overweight) on 11-05.
- **Criteria:** 1 through 4 not met.
- **Recommendation: hold.**

### ROK — HOLD

- **Tape:** 361.93 (11-20) to **402.62 (12-04)**, +2.1% against cost. The 11-20 intraday low was 360.47, so the $360 review level (criterion 6) was not breached.
- **Investor Day follow-through (SECONDARY):**
  - Guidance was reaffirmed: enterprise margin midpoint about 25%, organic framework 5–8%.
  - **FY27 consensus adjusted EPS is $14.97**, above criterion 2's ~$14.55 line.
  - Analysts: Wells Fargo Equal Weight at $426, Mizuho raised to $415, KeyBanc Overweight at $510. No downgrade.
- **Tariffs (criterion 3):** FY26 10-K (11-12, CONFIRMED): CBP paid $103M of IEEPA refunds, and the $85M customer refund program completes in 2027. No incremental liability.
- **Insiders (criterion 5):**
  - The CTO sold 2,980 shares under a 10b5-1 plan on 11-30. The treasurer sold 500 shares on 11-12. The CEO **bought** 4,000 shares on 11-09.
  - No CEO or CFO sale, so criterion 5 is not met.
- **Criteria:** 1 through 6 not met.
- **Recommendation: hold.** The minor residual is that Emerson and Siemens December commentary was not specifically searched.

### EXPE — HOLD

- **Tape:** 234.96 (11-20) to **258.23 (12-04)**, +0.5% against cost.
- **Company:**
  - **Kiwi.com acquisition announced 11-25** (BusinessWire, CONFIRMED). Terms were not disclosed and close is expected in 1H 2027. It is the fourth 2026 deal; BTIG estimates more than $1B in total. Criterion 4 of this entry does not name M&A.
  - B2B partner additions announced 12-01 (CONFIRMED).
  - The Q4 B2B growth step-down was already known from the 11-04 call.
- **Data breach:**
  - A third-party supply-chain breach was confirmed 11-12. The extortion group claims about 830M loyalty rows; this is an interested-party claim and **UNCONFIRMED**.
  - No 8-K was found. A class action is being explored.
  - It maps to no criterion. It is noted as a slow-burn reputational item only.
- **Gulf (criterion 2):**
  - Hormuz attacks have intensified, the US Embassy in Bahrain warned of possible airspace closures (12-02), and Saudi-route suspensions run through 12-31.
  - **No Gulf airspace closure and no fuel spike:** Brent was 91.63 on 12-04, within the 90–95 band, and WTI about 82 (both SECONDARY).
  - **Not met, marginally closer.**
- **Criterion 3 (AI bypass):** no new launch. Booking said agentic traffic is "significantly below 1%".
- **Analysts:** BTIG Buy at $400 (12-01). Consensus Hold at about $316. No downgrade wave.
- **Criteria:** 1 not met; 2 not met but closer; 3 not met; 4 not met on the visible evidence.
- **Recommendation: hold.** Residual: FY27 EBITDA consensus could not be read, because FMP `analyst` is denied on the plan tier.

### RELY — HOLD

- **Tape:** 19.83 (11-20) to **24.17 (12-04)**, +8.0% against cost.
- **CEO open-market buy:** 50,000 shares at about $21.78 on 11-30, about $1.09M (Form 4 via TIKR, SECONDARY).
- **UBS, 12-01 (SECONDARY):**
  - Q4 revenue growth of 20–21%, consistent with the 11-04 guide of $531–533M (CONFIRMED).
  - FY27 revenue growth "high teens", at the lower end.
  - No pre-announcement.
- **Analysts and consensus:**
  - Oppenheimer initiated at Outperform with a $30 target (12-03). No cuts.
  - FY27 consensus: revenue about $2.30–2.36B against the criterion line of about $2.28B (**thin margin**); EPS $1.65–1.76 against about $1.50.
- **Peers:** Western Union is on track for guidance. Wise's FCA filing (11-12, CONFIRMED) puts it in the upper half of its range. No sector re-pricing.
- **Remittance tax:** still 1%, with no new legislation.
- **Criteria:** 1 through 5 not met. Criterion 1's revenue leg is the closest.
- **Recommendation: hold.**

### IRTC — HOLD

- **Tape:** 97.74 (11-23) to **101.00 (12-04)**, +10.5% against cost. The low close was 96.70, so the $80 level was not near.
- **Zio MCT (criterion 1):**
  - At Evercore and Citi (12-01/02, SECONDARY), management reaffirmed a "2027" submission but was "intentionally vague on timing". It prioritised MCT behind the integrated AT plus VitalPatch launch.
  - **This is softer than "H1 2027" but is not a slip beyond 2027.**
  - Warning-letter remediation is described as complete, awaiting reinspection.
- **DOJ (criterion 2):** talks were called "constructive", with resolution expected within "the next couple of quarters". No charge and no amount.
- **Outlook (criterion 3):**
  - 2027 framework: Zio Monitor growing mid-teens, Zio AT roughly flat, EBITDA at least 16%.
  - Zio AT flat sits at the boundary of "worse than flat", not past it.
  - No pre-announcement. Formal guidance is due early 2027.
- **CMS (criterion 5), checked by the orchestrator this run:**
  - The CY2027 PFS final rule CMS-1848-F went on display **2026-11-04** and was published 11-09 (CMS page, CONFIRMED). That is before this tranche's 11-16 entry.
  - The proposed rule had codes 93243, 93247 and 93229 at roughly +3% (MDDI, SECONDARY). iRhythm's comment letter asked CMS to finalise as proposed.
  - The conversion factor falls from 33.4009 to 32.6286 for 2027 (CMS fact sheet, CONFIRMED).
  - No report of a final-rule cut to the ambulatory ECG codes was found. **Not met.** The exact final per-code rates (RVU27A) were not extracted.
- **Analysts:** Citi Hold at $124 (12-03); BofA Buy at $150 (12-04).
- **Criteria:** 1 through 7 not met.
- **Recommendation: hold.**

### ARQT — HOLD

- **Tape:** 27.66 (11-23) to **29.86 (12-04)**, +5.9% against cost. On 12-01 the stock fell 4.3% on the window's heaviest volume (1.36M) with no news found.
- **FDA OPDP untitled letter (RAPS, 12-02, SECONDARY):**
  - It cites a Good Morning America ZORYVE segment for omitting risk and overstating "immediate relief". The video has been removed.
  - This is a **promotional** action. Criterion 6 names a "safety/label or payer-coverage action", so it is not met.
  - It touches the marketing push behind criterion 3 and is noted as slow-burn.
- **Vitiligo Phase 2:** topline due by year-end 2026 (CONFIRMED). This is the binary event, and D1 owns it on the day.
- The ATM was upsized to $200M with none used as of the 10-Q (CONFIRMED). No weekly TRx data since the Q3 deck.
- **Criteria:** 1 pending; 2 through 6 not met; 3 unmeasured.
- **Recommendation: hold.**

### SM — HOLD

- **Tape:** 28.11 (11-23) to **29.60 (12-04)**, −8.7% against cost.
- **Company and oil:**
  - **The $0.22 dividend was declared unchanged on 11-30** (CONFIRMED). That is criterion 3's dividend leg, affirmatively not met.
  - No 8-K since 11-04. The Uinta terminal expansion is still on for Q1 2027, and 2027 guidance comes in February.
  - The Q3 10-Q flags a 106-well gathering commitment, due 12-31, that will probably not be met; SM believes the shortfall is excused. Watch item, not a criterion.
  - Brent was 90–95 over the window and WTI about 82–84.
  - An interested-party blog attributes November's slide to selling by former Civitas holders and tax-loss selling (UNCONFIRMED).
- **Criteria:** 1 through 4 not met.
- **Recommendation: hold.**

### SYY — HOLD

- **Tape:** 78.17 (11-20) to **83.38 (12-04)**, +6.6% against cost. Price-level and mechanical evaluation belong to D1 on its first run back, per step 6.
- **FTC (criterion 2):**
  - No new development. The second-request response was substantially complete as of 11-03, and close is expected by fiscal Q3 2027 (CONFIRMED).
  - The Independent Restaurant Coalition and some members of Congress oppose the deal (SECONDARY).
  - No suit and no divestiture demand.
- **Guidance and analysts:**
  - FY27 adjusted EPS growth of 9–11% and local volume of about 2.5% were reiterated 11-03.
  - Bernstein Hold at $85 (12-02). JPM and Citi made single-firm trims before the window.
  - No cascade.
- **Traffic (criterion 4):** restaurant traffic was about −2% (Sysco 10-Q), at the line. But Sysco local cases rose 2.7%, and USFD and PFGC have not cut volume guides. **Not met. The two-legged criterion needs both legs.**
- **Criteria:** 1 through 4 not met.
- **Recommendation: hold.**

---

## STEP 4 — SECTOR AND MACRO CONTEXT

### 4a. The tape: from VIX ELEVATED back to calm, then a jolt on 12-04

**Closes.** 11-20 to 11-24 are from the warehouse; 11-25 onward are from FMP `chart`, external and SECONDARY. FMP agrees with the warehouse on all nine overlapping values.

| | 11-20 | 11-23 | 11-24 | 11-25 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY | 689.81 | 722.29 | 718.78 | 716.70 | 728.32 | 732.92 | 739.05 | 738.86 | 739.18 | 728.08 |
| ^VIX | 35.89 | 26.62 | 26.36 | 28.29 | 23.81 | 21.96 | 19.26 | 18.38 | 18.46 | 21.67 |
| Brent | 92.57 | 89.37 | 91.40 | 94.61 | 90.84 | 90.44 | 94.79 | 95.33 | 92.94 | 91.63 |

**What happened.**
- The 11-20 correction low reversed hard: SPY rose 4.7% on 11-23, and the VIX fell back below 20 by 12-01.
- **12-04:** S&P −1.2% and Nasdaq −2.4%, with the VIX +17%. The causes were the WSJ report on OpenAI's revenue shortfall and November payrolls of **−6k** against about +88k expected, with 78k of downward revisions (SECONDARY).
- That is the first macro evidence in this book's life of an **AI-financing narrative turning** and a **labour market rolling over at the same time**.

### 4b. Rates and the Fed — a hiking cycle into a negative payroll print

- The FOMC on 12-09 has a 25 bp **hike** about 96% priced (CME FedWatch on 12-04, SECONDARY), with a January follow-up about 70% priced.
- October PCE was 3.8% and core 3.3%. November CPI is due 12-10.
- The 10-yr was about 5.02% and the 2-yr about 4.80% at the 12-04 close (SECONDARY).
- **Thesis-mechanics read:** a hike into negative payrolls is the classic setup for a growth scare.
  - The B book's rate-sensitive names are MCY (duration, criterion 3 at 5.5%), RELY and EXPE (consumer), and SYY (restaurant traffic).
  - Their criteria are about **company or peer guidance**, not macro prints. The macro read stays context, not invalidation, until it reaches a guide.

### 4c. The shock price leg — `latent`, inside the plateau band

- `state.shock_price_leg_status` at its last mark (2026-11-24): state `latent`, baseline 84.73, peak 116.72, midpoint 100.725, plateau median 92.635. `plateau_band_holds` TRUE and `price_leg_elevated` FALSE.
- The view has not been refreshed since 11-24, because D2a has not run. **The external Brent closes from 11-25 to 12-04 (90.44–95.33) stay below the 100.725 midpoint and around the plateau median.**
- So on the external leg the mechanical price-leg proxy would not have flipped elevated in the dark window. D2a recomputes from the curated series on resumption, and that is authoritative.
- **Geopolitics (SECONDARY):**
  - The Hormuz conflict is ongoing, with no ceasefire.
  - Iran says the strait stays closed until its demands are met. A US blockade of Iranian ports is in place.
  - At least 15 commercial ships were struck between mid-November and month-end (NYT).
  - An IRGC claim of five tankers on fire on 12-05 is an interested-party claim and UNCONFIRMED.
  - **Brent has not responded beyond the 90–95 band.** The market is treating the strait as already priced.
- W1 records an open `geopolitical_qualifying_event` regime-refresh request (trigger_run_start 2026-11-23). That is M1/D2a's.

### 4d. Thesis-mechanics read for B

- B's edge is post-event over-reaction reverting. It did revert: 10 of 14 tranches are above cost, after being bought into the 11-16 to 11-20 correction.
- The **laggards are the names with no company-specific catalyst to re-rate on** (ANDE, MCY, SM). Their entries all classify that state as non-exit-triggering.
- The AR_orc DO-NOT-ACTIVATE router verdict for B (`be6252e3`, 11-22) governs new entries, not these holds.

---

## STRATEGIES A, C AND E — no position

`state.current_positions` has no A, C or E rows. There is nothing to review.

---

## COVERAGE STATED HONESTLY

- **Covered:**
  - all 14 in-scope tranches, over **2026-W48–W49** (11-22 to 12-06);
  - the D1 records through 11-24 as already-detected evidence;
  - the seven D1-dark sessions as handed-forward evidence.
- **Not covered, or covered only partly:**
  - post-11-24 ethanol board crush;
  - the ANDE Louisiana RFS article, which was not opened;
  - the MCY peer tape;
  - the 13G/A filer identities for NRIX;
  - FY27 EBITDA consensus for EXPE (FMP `analyst` is denied on the plan tier);
  - weekly Rx/TRx data for RVMD and ARQT (no free source);
  - the exact final CY2027 per-code ECG rates (RVU27A not extracted);
  - Emerson and Siemens December commentary for ROK;
  - an EDGAR check of RELY S-3/8-K filings.

  None of these is needed to reach the recommendations above. MCY's are named as its further-research gaps.
- **Data-source note:** FMP `chart historical-price-eod-full` and `analyst` returned ACCESS DENIED (plan tier) for some calls, while `historical-price-eod-light` worked. That is a plan-tier boundary, not an outage. The SEARCH GUARD did not trip: no Parallel call failed.

## OBSERVED, NOT ADJUDICATED — for D1 on its first run back (do not re-flag)

- **MCY criterion 5:** the review level ($79) was crossed on the 12-03 and 12-04 closes, on below-recent volume.
- **ANDE criterion 5:** still crossed; a new post-event low of 42.62 on 11-25, on 209.8k shares.
- All price-level and mechanical exit conditions for the seven dark sessions are D1's to sweep and D2's to convert. This file does not evaluate them (step 6).

## FILED / CHANGED THIS RUN

- `Weekly_Position_Deep_Dive.md` rewritten (2026-W49).
- `ops.web_calls`: a batched insert covering every metered call this run made by the orchestrator and all four sub-agents.
- **No `ops.alerts` row.** There is no material weekly-only thesis finding, so the `immediate_action_flagged` alert is not owed. The blackout is already alerted (`712b85cb`, `2ec39933`, `c685a93e`, plus the open IBKR connector criticals).
- **No `events.queue_events` row.** W3 mints none; W4 owns the handoff.

## STEPS 1–6, DISPOSED

1. **Thesis status:** reviewed for all 14 tranches over W48–W49. Cumulative drift is confined to ANDE, MCY and SM with no company-specific cause.
2. **Competitive landscape:**
   - peers checked per name: GPRE, USFD/PFGC, Snowflake/Dynatrace/Cloudflare/AWS, Western Union/Wise/Intermex, Booking/Airbnb, Erasca;
   - none trips a criterion.
3. **Fundamental developments:** filings, guidance, conference remarks and analyst actions reviewed per name. No guide cut, no broker downgrade cascade, no adverse 8-K.
4. **Sector and macro:** see Step 4. Context only.
5. **Invalidation signals:**
   - **moved closer without meeting:** DDOG 2, ECG 2/3, RVMD 2, EXPE 2, ANDE 3 (pending request), MCY 3 (10-yr near 5%);
   - **met:** none on a thesis criterion;
   - **review triggers crossed:** MCY 5 and ANDE 5, handed to D1.
6. **Time to resolution:**
   - All 14 tranches run on the same 2027-01-15 timeline. Mechanics are D1/D2's.
   - Thesis-specific resolution risk: RVMD (the Q4 sales test is likely unobservable in-window) and NRIX (the tox content is unavailable).
   - Dated binaries inside the window: ARQT vitiligo by year-end and NRIX ASH around 12-12 to 12-15. D1 owns them on the day.

## WHAT W4 OWES ON THIS FILE

- **No `WEEKLY-THESIS-ACTION` flag.** Nothing for D2 to revalidate or convert.
- **One further-research recommendation (MCY)**, with its gaps named above. It is a research referral, not a trade action. W4's queue-only handoff decides whether it warrants a queue row.
- **ANDE, NRIX and RVMD are cleared back to hold.** Their W47 referrals were consumed by D2's 11-23 checkpoints.
