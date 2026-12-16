2026-W51

# W3 — Open-Position Deep-Dive (Strategies A, B, C, E)

**Run:** catch-up of the missed 2026-12-13 slot (miss_key `W3|2026-12-13`), run_date **2026-12-15** (America/Denver), executed ~04:20–04:45 UTC 2026-12-16, hosted inline by OPS2.
**Evidence window:** 2026-12-06 09:13 UTC (W3's last `completed` row, 2026-W49) to 2026-12-16 ~04:40 UTC, **covering 2026-W50–W51**. The W50 slot (12-13) halted on the BigQuery de-auth of 12-13..12-14 (halt record commit f135b9fe), so this file covers both weeks. Nothing durably recorded in W50 by D1/D2 is re-emitted.

**NO `WEEKLY-THESIS-ACTION` FLAG.** No position has a cumulative, slow-burn completion or invalidation finding that meets its criterion on confirmed evidence.

**Recommendations (15 in-scope B tranches):**
- **11 hold:** ROK, RVMD, MTRN, EXPE, MCY, DDOG, ECG, SM, ALB, AZO, CYTK.
- **1 further research:** ANDE (ethanol board crush at or below criterion 4's ~$0.10/gal line on a derived measure; duration and an authoritative series are the gap).
- **3 exit already routed by D1/D2 — no W3 recommendation:** IRTC (convergence), ARQT (convergence), NRIX (invalidation_1). D2 staged all three on 2026-12-15 (IBKR instructions 101/102/103, decisions `09a736ac`, `d9f26476`, `f775067a`) for the 12-16 session.
- Last cycle's further-research name (MCY) was handed to D2's 12-07 checkpoint `a907b18e`, which resolved HOLD. This run keeps it at hold; see its section.

---

## THE BOOK, RE-ESTABLISHED

**What `state.current_positions` shows (read 2026-12-16 ~04:20 UTC):**
- **15 Strategy B tranches**: 12 `OPEN` and 3 `EXIT_PENDING` (IRTC, ARQT, NRIX, echoed by D2 2026-12-15 23:20 UTC).
  - 11 from the 2026-11-16 cohort (`B:<T>:2026-11-15`, timeline 2027-01-15).
  - **3 new since W49**, filled 2026-12-09 (D2a `8bb64737`): **AZO, ALB, CYTK** (`B:<T>:2026-12-08`, timeline 2027-02-07). Their entry theses are D2 `9e602599`, `cde19332`, `4671f7c0`.
- **Closed since W49:** SYY (convergence fill 12-08, `2d6e47c7`, realized +18.28) and RELY (convergence fill 12-08, `00150424`, realized +31.36).
- **0 A, 0 C and 0 E positions.** D's tranches are `review_cadence: long_horizon` (M3's).
- **Roster:** the reactive set is A, B, C and E (`strategy/roster.yaml`).
- **B router:** ACTIVATE from M4 12-08 (`dfd57dcf`), back to DO-NOT-ACTIVATE from D2's measured-trigger review on 12-10 (`2743770b`, VIX HIGH, beta sell-off). That governs new entries and adds, not these holds.

**Prices.** All closes are from `state.daily_marks_curated` (IBKR via D2a), which holds every session through 2026-12-15. No external price re-sourcing was needed. Cost per share is `cost_basis / shares`, including commission. The window low is the lowest close from 12-07 to 12-15.

| Ticker | Cost/sh | 12-04 close | 12-15 close | vs cost | Window low close (date) |
|---|---|---|---|---|---|
| ANDE | 55.42 | 44.20 | 40.64 | −26.7% | 40.30 (12-11) |
| MCY | 87.58 | 78.63 | 73.15 | −16.5% | 73.15 (12-15) |
| SM | 32.41 | 29.60 | 26.28 | −18.9% | 26.28 (12-15) |
| EXPE | 256.97 | 258.23 | 228.86 | −10.9% | 228.86 (12-15) |
| ROK | 394.18 | 402.62 | 370.62 | −6.0% | 370.62 (12-15) |
| CYTK | 53.05 | — | 49.94 | −5.9% | 49.64 (12-11) |
| ALB | 81.17 | — | 76.77 | −5.4% | 76.77 (12-15) |
| AZO | 3042.63 | — | 2954.18 | −2.9% | 2954.18 (12-15) |
| ECG | 82.75 | 88.40 | 81.08 | −2.0% | 79.94 (12-10) |
| MTRN | 194.81 | 209.46 | 198.08 | +1.7% | 190.15 (12-10) |
| RVMD | 172.27 | 187.32 | 175.31 | +1.8% | 175.31 (12-15) |
| DDOG | 182.64 | 186.54 | 187.03 | +2.4% | 165.35 (12-11) |
| NRIX | 15.37 | 15.25 | 15.43 | +0.4% | 14.26 (12-08) |
| ARQT | 28.20 | 29.86 | 32.23 | +14.3% | 29.50 (12-10) |
| IRTC | 91.40 | 101.00 | 113.90 | +24.6% | 105.65 (12-08) |

**Book shape.**
- W49 had 10 of 14 above cost. Now 6 of 15 are, and 3 of those 6 are exiting.
- SPY fell 5.4% over the window (728.08 → 688.57) and the VIX went 21.67 → 25.40. The drift is overwhelmingly market and sector beta: the 12-10 AI-financing sell-off, a Fed hike, and oil.
- The four deep laggards (ANDE, MCY, SM, EXPE) each have a named sector or macro driver, set out below. Only EXPE has a company-specific analyst action.

---

## PER-POSITION REVIEW — Strategy B

**Method.**
- **D1 coverage taken as already detected:** every D1 add-candidate review since W3's last completion (`392354da`, `95145b92`, `dff6fef8`, `e3d0fe5c`, `39ec03c0`, the landed degraded `18f88d06` / `7f6bd84d`, and `3709a238`) and the D1/D2 run-log narratives for 12-06 to 12-15.
- **Items D1 already recorded, not re-filed here:**
  - SM's South Texas sale (D1 12-07/12-08: "invalidation_2 ambiguous, needs re-baselining");
  - RVMD's GC departure;
  - the NRIX STAT6 termination (exit routed);
  - the ARQT vitiligo PoC;
  - the EXPE Jefferies downgrade (D1 12-15: one note, not a wave).
- **New work this run:** 13 Parallel `web_search` calls on slow-burn peer, analyst, policy and filing evidence across both weeks. The orchestrator ran all of it; there were no sub-agents. No FMP or IBKR call was needed.
- **Source grades:** CONFIRMED means an issuer, SEC or regulator page. SECONDARY means a wire, transcript or aggregator. UNCONFIRMED means an anonymous or interested-party report.

### ANDE — **FURTHER RESEARCH** (criterion 4 crush leg at or near the line on a derived measure)

- **Thesis:** an acquirer M&A financing overhang. Harvestone costs about $915M, debt-funded.
- **Tape:** 44.20 (12-04) to **40.64 (12-15)**, −26.7% against cost, with a window low of 40.30 on 12-11. Criterion 5's $52 review trigger has been engaged since 11-18; D2 reviewed it 11-23 and D1 carries it daily. Not re-flagged.
- **Criterion 4 (slow-burn, the reason for further research):** "Ethanol crush margins collapse below ~$0.10/gal (board crush) for a sustained period". **No published board-crush series was found.** The figures below are this run's own derivation from SECONDARY inputs, with board crush = ethanol $/gal − corn $/bu ÷ 2.8:

  | Week | Chicago ethanol | Corn | Board crush |
  |---|---|---|---|
  | Late Nov | about 1.71–1.76 | about 4.40–4.46 | about $0.14–0.17/gal |
  | 12-04 | 1.68 | Dec 4.50 / Mar 4.65 | about $0.02–0.07/gal |
  | 12-11 to 12-14 | 1.60 | Dec 4.27 / Mar about 4.45 | about **$0.01–0.08/gal** |

  - Sources: PFL RIN Recap 12-07/12-14, Farmers Co-op 12-14, USDA AMS 12-04, ADMIS 12-08/12-09.
  - D6 RINs fell from $1.62 (12-01) to $1.33 (12-11).
  - **Offsetting evidence:** EIA ethanol output rose to 344M gal/week in the week to 12-04, up 6% year on year, so plants are not idling. DDGS rose to about $160–214/ton and corn oil is about 63–65¢/lb. 45Z still adds 10–20¢/gal (CoBank 12-10). So all-in plant economics stay positive. The criterion names *board* crush, however.
  - **Status: the board leg sits at or under ~$0.10/gal for about two weeks on a derived measure. "Sustained" is not established, and the series is not authoritative.** This is not a confirmed invalidation, so no weekly-thesis-action.
- **Other criteria:**
  1. **Deal and financing:** no 8-K since 11-06. Close is still guided Q4 2026 to early Q1 2027 (CONFIRMED 8-K and 10-Q). Not met.
  2. **Guidance cut, covenant issue or equity issuance:** none found. Not met.
  3. **Policy:** the Alabama/Louisiana partial-waiver petition for 2027 RFS (EPA PDF, 11-09, CONFIRMED) is still a request, not a grant. EPA's SRE reallocation decision is not expected before late Q1 2027 (CoBank). The 2028+ RVO proposal slipped to 1H 2027. No 45Z/45Q action. Not met.
  5. Review trigger engaged; D1 owns it.
- **Recommendation: further research.** The specific gap: **an authoritative daily board-crush series** (CBOT ethanol and corn futures, or a published crush such as ISU/AgManager's December update) for 12-01 to date, and whether it stays under $0.10/gal into late December. If it does, criterion 4 is met on its own terms and D2 should adjudicate. This is a research referral for W4's queue-only handoff, not a trade action.

### MCY — HOLD (was further research; D2 checkpoint 12-07 `a907b18e` resolved HOLD)

- **Tape:** 78.63 (12-04) to **73.15 (12-15)**, −16.5% against cost, a new 52-week low. Criterion 5 ($79 review trigger) is still crossed and owned by D1, which carries it daily.
- **W49's three gaps:**
  1. **Peer tape:** D2 measured it 12-07 (MCY −7.8% vs KMPR −6.6%, PGR −2.7%, ALL −0.9%, TRV +2.0%). This run adds the **sector driver**:
     - Fitch moved the US P&C 2027 outlook to **"deteriorating"** on 12-07/09, forecasting a combined ratio of 96–97% against 92.6% in 2026 (Reinsurance News, Insurance Daily, ProgramBusiness; SECONDARY).
     - Travelers, Cincinnati and W.R. Berkley also fell on 12-11.
     - The slide is a sector re-rating plus no company news.
  2. **Primary-source catalyst:** none found. A director (Joshua Little) bought shares again on 12-07. A Kalkine headline (12-08) says Mercury refinanced its senior notes; that is debt refinancing, not a capital raise, and was not opened. The California DOI bulletin (week of 12-10) warns insurers against treating 2027-01-07 as a universal Eaton/Palisades suit deadline. That lengthens the claims tail at the margin; it is not a reserve disclosure.
  3. **Rate leg:** the 10-yr is about 4.86% (D1 12-15), *further* from criterion 3's 5.5% than at W49 (about 5.02%), even after the 12-09 FOMC hike to 4.00–4.25%.
- **Criteria:**
  1. Not met; no adverse Palisades/Eaton disclosure.
  2. Not met.
  3. Not met.
  4. **Affirmatively not met:** Fitch explicitly kept **Mercury's Positive Outlook**, naming Mercury as the only Positive in its rated P&C portfolio (12-09). Raymond James stays Strong Buy at $100. The dividend of $0.3175 is intact, with ex-date 12-17.
  5. Review trigger engaged; D1's.
- **Recommendation: hold.** The W49 gaps are closed. The drift is sector-driven with no criterion movement.

### SM — HOLD (D1's "invalidation_2 needs re-baselining" note addressed)

- **Tape:** 29.60 to **26.28**, −18.9% against cost. Brent (BZUSD) fell from 91.63 to **83.28**, and XLE was −4.81% on 12-11 and −2.26% on 12-15.
- **Briscoe divestiture (8-K and press release 12-07, CONFIRMED):**
  - It sells the remaining South Texas assets to BKV for $2.0B cash: 95k net acres, 350 wells, about **46 MBoe/d** in Q3, 36% oil.
  - All proceeds go to debt. Pro forma net debt is about $4.5B and leverage below 1.0x, "more than a year ahead of plan".
  - The buyback doubles to $1B on closing. Closing is expected Q1 2027 (HSR); the outside date is 2027-02-28.
- **The re-baselining question, worked through:**
  - Criterion 2 is "2027 formal guidance (Feb) or an 8-K showing production below 435 MBoe/d baseline". Q3 production was 433.1 MBoe/d (10-Q, CONFIRMED), so the sale mechanically puts pro forma production at about 387 MBoe/d.
  - But neither observable named by the criterion falls inside this tranche's window. The February guidance and the post-close reporting both come after the **2027-01-15** time exit, and the 12-07 8-K reports a disposal, not a production shortfall.
  - The criterion's intent is an operating shortfall. A priced, deleveraging sale that the 11-16 entry thesis anticipated (the $1B divestiture commitment after Civitas) is the opposite signal for criterion 3.
  - **Read: not met, and not triggerable in-window by the sale itself.** That resolves D1's open note for this tranche's life.
- **Criteria:** 1 not met (no guidance cut; Uinta terminal not reported slipping). 2 not met (see above). 3 not met; the buyback expanded and the leverage target was pulled forward. 4 not met.
- **Recommendation: hold.** The tranche is tracking oil beta. The entry lists "adverse mark-to-market without news" as non-exit-triggering.

### EXPE — HOLD

- **Tape:** 258.23 to **228.86**, −10.9% against cost: −6.0% on 12-14 and −4.9% on 12-15.
- **Analyst actions since W49 (SECONDARY):**
  - **Jefferies downgraded Buy → Hold, $325 → $280 (12-14).**
  - Guggenheim initiated Neutral at $265 (12-07/08), calling EXPE the "most at risk" OTA for AI-agent disintermediation and forecasting 2027 bookings growth slowing to 6%.
  - BofA maintained Buy at $367 (12-15).
  - Insider sales were small (CLO 3,506 shares 12-04; CAO 1,477 shares 12-02).
  - Consensus is still Hold. MarketBeat has 13 Buy / 19 Hold / 2 Sell, with no new Sell.
- **Criterion 4** ("FY27 consensus EBITDA cut >5% or a rating downgrade wave (multiple Hold→Sell)"): one Buy→Hold and one Neutral initiation are **not a wave of Hold→Sell**. Not met. The FY27 EBITDA consensus could not be read; this is still a residual gap, as at W49.
- **Criterion 3 (AI bypass):** Guggenheim's thesis is commentary, not "a major AI agent/platform launch with direct supply deals". Not met.
- **Criterion 2 (Gulf):** Brent fell to 83.28, below the entry's WTI ~88–90 frame. Hormuz tanker incidents on 12-14/15 put only a floor under crude (D1 12-15). Moved *away* from the line.
- **Criterion 1:** no guide cut by Expedia or its peers; the Q4 guide of 3.3–5.2% is unchanged. Not met.
- **Recommendation: hold.** The cumulative evidence is a sentiment and multiple reset on an already-known Q4 slowdown, not a criterion event.

### ROK — HOLD

- **Tape:** 402.62 to **370.62**, −6.0% against cost. That is above criterion 6's $360 level, and criterion 6 also requires "on news".
- **Evidence:** no rating change found in the window. The AGILOX acquisition (announced 11-18) closes fiscal Q2 2027. The NVIDIA edge-AI demo (12-03) is product news.
- **Macro read (MarketBeat 12-07):** factories running with spare capacity and a hiking Fed; FY27 leans on semiconductor and data-center demand. That ties ROK to the AI-capex narrative under DDOG/ECG below, but criterion 4 needs *order cancellations or customer capex cuts tied to moratorium legislation*, and none was found.
- **Criteria:** 1 through 6 not met. Residual: Emerson and Siemens December commentary was not specifically searched; the same gap as W49.
- **Recommendation: hold.**

### DDOG — HOLD (criterion 2 narrative moved closer again; not met)

- **Tape:** 186.54 → 165.35 (12-11 low) → **187.03** (12-15, +6.3% that day on Oracle's cloud beat), +2.4% against cost.
- **The slow-burn item, criterion 2** ("AI-lab financing failure/capex pullback that cuts their cloud spend"):
  - **Nscale paused construction of its Anthropic Monarch campus** (West Virginia) on 12-09 pending financing, targeting a Q1 2027 close. It also scrapped its $1.65B Anyscale deal and delayed its IPO (Reuters, Fortune, CNBC, DCF; SECONDARY).
  - **NVIDIA's 10-Q (12-09, CONFIRMED)** says neoclouds "have experienced, and may continue to experience, delays or changes in planned capital raising"; neocloud capacity commitments fell from $36B to $32B.
  - **Bloomberg Intelligence cut its 2027–30 neocloud capex forecast by about 40%** (12-07).
  - The OpenAI raise and revenue stall are as at W49.
  - **This is cumulative drift toward criterion 2, but it is a neocloud builder's financing delay, not an AI lab's financing failure or a named AI customer cutting observability spend.** Anthropic is not reported cutting cloud spend. Hyperscalers still guide 2027 capex up (GREEENER 12-12 summary).
- **Company:** at the Barclays conference (12-09), the CFO reiterated the existing framing. Wells Fargo kept Buy at $300 and Stifel Buy at $245 (12-11). No pre-announcement. Not met on criterion 3.
- **Criteria:** 1 not met. 2 not met, closer. 3 not met.
- **Recommendation: hold.** Watch item: a named AI lab cutting committed cloud or observability spend, or an Anthropic/OpenAI financing failure, would engage criterion 2; D1 detects that on the day.

### ECG — HOLD

- **Tape:** 88.40 to **81.08**, −2.0% against cost. The window low of 79.94 is well above the $70.44 review level.
- **Criterion 2 (statewide freeze reaching permitted projects in TX, OH or GA):**
  - Texas TCEQ permit review resumed 11-17. ERCOT filed its Batch Zero large-load verification on 12-10 (344 of 362 qualified, 18 disqualified). The interconnection and energization hold has not been formally lifted, and the PUC meets 12-17 (SentiSense, AIStockWire; SECONDARY).
  - That is an interconnection-study hold, not a permit freeze on permitted projects, but it is the item to watch.
  - Ohio and Georgia actions remain local (St. Clair Township ban, 12-07; Amazon ended its project there; Savannah extended its pause).
  - Oregon's statewide state-permit pause (since 10-09) is not a named state.
  - Not met.
- **Criterion 3 (hyperscaler or Nvidia 2027 pullback):** none. Hyperscalers still guide 2027 up. The neocloud pullback (see DDOG) is a different tier, and Nvidia's China shipment halt (12-15, Reuters, UNCONFIRMED sources) is a China revenue item, not a capex pullback. Not met.
- **Analysts:** Stifel cut its target $139 → $112 (Buy, 12-08). Consensus is Moderate Buy.
- **Criteria:** 1 through 5 not met.
- **Recommendation: hold.**

### MTRN — HOLD

- **Tape:** 209.46 to **198.08**, +1.7% against cost (12-10 low 190.15, −8.7% that day on the AI-hardware sell-off).
- **Criterion 2 (export controls and customer capex):**
  - The FY27 NDAA texts in both chambers carry chip-export language: the AI Overwatch, MATCH and Chip Security Acts (Manufacturing Dive 12-11). **Not enacted.**
  - Nvidia's reported halt of compliant China chip shipments (12-15) is a company action on GPUs, not a materials-demand rule.
  - No foundry or OEM wafer-start cut was found.
  - Not met; watch NDAA enactment.
- **Company:** the GC succession 8-K (12-04) was covered at W49. No analyst action found; consensus is Buy, $273, from 3 analysts.
- **Criteria:** 1 through 4 not met.
- **Recommendation: hold.**

### RVMD — HOLD

- **Tape:** 187.32 to **175.31**, +1.8% against cost.
- **Evidence:**
  - GC Cislini separation, 8-K 12-07 (CONFIRMED). Not a criterion; D1 already recorded it.
  - Canaccord initiated Buy at $220 (12-14); TD Cowen reiterated Buy at $270 (12-03). **No target cuts.** Consensus is Buy at about $261.
  - Q4 consensus is unchanged from W49 (the broker range is Truist about $287M to Jefferies $527M; D2's $406M). No sub-$350M consensus. Not met on criterion 4.
  - No new competitor data since Erasca (11-20, covered at W49).
- **Criteria:** 1 through 5 not met. Criterion 1 is still unobservable before 2027-01-15.
- **Recommendation: hold.**

### ALB — HOLD (new, entered 12-09)

- **Tape:** 81.84 (12-09) to **76.77**, −5.4% against cost.
- **Evidence:**
  - The Kemerton charge is still the 12-07 estimate of $2.3–2.6B, "primarily non-cash" (S&P Global, Bloomberg; SECONDARY of the CONFIRMED 12-07 release). No new 8-K. Criterion 1 not met.
  - **Bloomberg (12-11, UNCONFIRMED sources):** Albemarle is exploring a sale of its four China refineries (about 100kt LCE; Chengdu already in care and maintenance since 2025) with JPMorgan. **A divestiture exploration is not a curtailment, idling or impairment announcement.** A sale at a loss could produce one, which would engage **criterion 2** ("…impairments beyond Kemerton (… Chinese conversion)"). D1 detects that on the day.
  - Chile: Albemarle requested mediation in Atacama union talks. A supply-risk item, not a criterion.
  - Lithium carbonate is range-bound at about RMB 86k/t (InfoLink 12-09), down about 58% from the May high (Forbes/UBS). That is a market-tape decline, not "attributable to news (new supply from a major producer)". Criterion 5 not met.
- **Criteria:** 1 through 5 not met.
- **Recommendation: hold.**

### AZO — HOLD (new, entered 12-09)

- **Tape:** 3,080.50 (12-09) → 3,165.59 (12-11) → **2,954.18** (12-15, −5.70%, the S&P's worst that day, with no AutoZone news found), −2.9% against cost.
- **Evidence:**
  - Post-print target trims on Buy/Hold ratings: BofA $3,800 → $3,600, TD Cowen $3,850 → $3,650, Stifel → $3,375, Truist → $3,593; Mizuho raised to $3,045 (SECONDARY).
  - Management will stop updating the FY27 framework, and the CFO left 11-25. Both were known at the 12-08 entry event.
  - Domestic comps were +3.5% and DIY transactions improved (CONFIRMED 12-08 release).
- **Criteria:** 1 (FY27 outlook *lowered* or restatement): not met; ceasing updates is not lowering. 2 through 5 not met. The buyback has $730.1M remaining.
- **Recommendation: hold.**

### CYTK — HOLD (new, entered 12-09)

- **Tape:** 53.25 (12-09) to **49.94**, −5.9% against cost.
- **Evidence:**
  - Medison deal 8-K (12-08, CONFIRMED): $100M upfront, up to $485M in milestones, royalties in the low 30s %, about 50 ex-US territories.
  - At the Nasdaq London (12-08) and Piper Sandler (12-01) conferences: US new-to-brand share 45% at Q3-end, tracking above 50% by year-end, more than 90% six-month persistence, 3,000–4,000 US patients by year-end.
  - **No evidence the deal reflects a launch shortfall.** Criterion 1 not met.
  - Edgewise EDG-7500 is still planning its Phase 3 start in Q4 2026, with no new comparative data. Criterion 5 not met. No raise (3) and no downgrade cluster (4).
- **Criteria:** 1 through 5 not met.
- **Recommendation: hold.**

### IRTC, ARQT, NRIX — exit routed (no W3 recommendation)

- **IRTC:** convergence, close 113.90 ≥ 111. **ARQT:** convergence, 32.23 ≥ 32.00, after the positive vitiligo Phase 2 PoC on 12-08.
- **NRIX:** invalidation_1, literal. Sanofi terminated the STAT6 collaboration target (Nurix 8-K, 12-08). The positive ASH bexobrutideg data (12-14) is on a different asset.
- These are mechanical (IRTC, ARQT) and daily-detected (NRIX) exits that D1 detected and D2 converted. Per step 6, W3 adds nothing.

---

## STEP 4 — SECTOR AND MACRO CONTEXT

**Closes, all from `state.signal_marks_curated` (warehouse holds every session through 12-15):**

| | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 |
|---|---|---|---|---|---|---|---|---|
| SPY | 728.08 | 721.14 | 724.36 | 724.75 | 703.50 | 705.29 | 697.43 | 688.57 |
| ^VIX | 21.67 | 23.26 | 21.83 | 20.73 | 26.23 | 23.25 | 24.61 | 25.40 |
| BZUSD | 91.63 | 89.53 | 90.84 | 90.01 | 89.65 | 84.77 | 84.78 | 83.28 |

- **The tape:**
  - 12-10: SPY −2.9% and the VIX into HIGH, on the Nscale financing pause plus NVIDIA's 10-Q neocloud warning and hike pricing. D2 flipped B to DO-NOT-ACTIVATE that night.
  - 12-14/15: a renewed chip sell-off, plus a hot core PPI with the dollar index at about 106.75.
- **Rates and the Fed:**
  - The FOMC **hiked 25 bp to 4.00–4.25% on 12-09** and signalled more (ADMIS, FrontierPicks, SECONDARY). The 10-yr is about 4.86% (D1 12-15).
  - ECB and BoE are expected +25 bp on 12-17, and the BoJ a hike on 12-18 (D1 12-15).
  - For B's rate-sensitive names (MCY, EXPE, AZO/consumer), the criteria are company and peer events. Macro stays context.
- **Shock price leg (`state.shock_price_leg_status`, 12-15):**
  - State `latent`, basis `retraced`.
  - Baseline 84.73, peak 116.72, midpoint 100.725.
  - Plateau median **89.83**, with `plateau_band_holds` **FALSE** and `price_leg_elevated` FALSE.
  - Brent 83.28 is now *below* the structure baseline, at about four-month lows on a 2027 surplus view (D1 12-15). This is mechanical context for D2a/M1; W3 does not grade it.
- **AI-infrastructure financing:** this is the macro thread connecting DDOG (criterion 2), ECG (3), ROK (4) and MTRN (2). It is a financing squeeze at the neocloud tier: wider spreads (CoreWeave bonds +557 bp), the Nscale pause, the BI −40% neocloud capex cut. It is **not** a hyperscaler pullback; Alphabet and Amazon guide 2027 capex up. No B criterion is written at the neocloud tier. **Thesis-mechanics read:** an escalation to a hyperscaler or AI-lab spending cut would engage three tranches at once, so it is the cluster risk to watch.
- **B thesis mechanics:** B's edge is post-event over-reaction reverting. Over W50–W51 the book was dominated by beta: SPY −5.4%, and Brent −9% for SM. Three tranches converged on target (SYY and RELY filled; IRTC and ARQT staged), which is the edge working. The laggards are again the names with no company-specific re-rating catalyst, plus EXPE's analyst reset.

---

## STRATEGIES A, C AND E — no position

`state.current_positions` has no A, C or E rows. There is nothing to review.

---

## COVERAGE STATED HONESTLY

- **Covered:**
  - all 15 in-scope tranches over **2026-W50–W51** (2026-12-06 09:13 UTC to 2026-12-16);
  - D1/D2 records 12-06..12-15 as already-detected evidence, including the deferred 12-13/12-14 rows landed 12-15.
- **Not covered, or covered only partly:**
  - an authoritative ethanol board-crush series (ANDE's further-research gap; the derived figure above is this run's arithmetic on SECONDARY inputs);
  - FY27 EBITDA consensus for EXPE (no free source read);
  - Emerson and Siemens December commentary (ROK);
  - the MCY senior-notes refinancing article (headline only, not opened);
  - weekly TRx/Rx for RVMD and CYTK (no free source);
  - an EDGAR full-text sweep per name (not run; issuer and SEC pages surfaced through search were used);
  - CYTK, ALB and AZO entry dates fall inside the window, so their "since last W3" span is since entry (12-09).
- **Data-source note:**
  - All prices came from the warehouse. No IBKR or FMP calls were made.
  - The SEARCH GUARD did not trip: all 13 Parallel `web_search` calls returned results, none failed, and no rate-limit text appeared.
  - BigQuery was live throughout.

## OBSERVED, NOT ADJUDICATED — for D1/D2 (do not re-flag)

- **ANDE criterion 4:** board crush derived at about $0.01–0.08/gal for the weeks of 12-04 and 12-11. Not adjudicated (no authoritative series; "sustained" not established). Routed as further research.
- **MCY criterion 5 and ANDE criterion 5:** both review triggers still crossed. D1 carries them daily; nothing new beyond new lows (MCY 73.15 on 12-15; ANDE 40.30 on 12-11).
- **SM criterion 2:** W3's reading is that the Briscoe sale is not an in-window trigger (see SM). Offered to D1/D2 as the re-baselining answer, not as a decision.

## FILED / CHANGED THIS RUN

- `Weekly_Position_Deep_Dive.md` rewritten (2026-W51).
- `ops.web_calls`: one batched insert covering the 13 Parallel `web_search` calls this run made (routine W3, run_date 2026-12-15).
- **No `ops.alerts` row.** There is no material weekly-only thesis finding, so `immediate_action_flagged` is not owed.
- **No `events.queue_events` row.** W3 mints none; W4 owns the handoff.

## STEPS 1–6, DISPOSED

1. **Thesis status:** all 15 tranches reviewed over W50–W51. The drift is beta and sector driven. The only cumulative thesis-specific movement is ANDE's crush leg.
2. **Competitive landscape:** peers checked:
   - P&C insurers under Fitch's sector outlook (MCY);
   - BKV as buyer (SM);
   - Booking/Airbnb via the OTA analyst set (EXPE);
   - neoclouds, CoreWeave and hyperscalers (DDOG/ECG);
   - Nvidia (MTRN/ROK);
   - Erasca (RVMD);
   - Camzyos/Edgewise (CYTK);
   - Advance Auto/O'Reilly (AZO);
   - Kwinana/IGO and Develop Global (ALB).
   None trips a criterion.
3. **Fundamental developments:** 8-Ks reviewed (SM Briscoe, CYTK Medison, RVMD GC, AZO Q1, ALB Kemerton), plus conference remarks, analyst actions and the Fitch sector outlook. No guide cut, no Hold→Sell wave, no adverse 8-K on any held thesis.
4. **Sector and macro:** see Step 4. Context only.
5. **Invalidation signals:**
   - **moved closer without meeting:** ANDE 4 (derived crush at the line), DDOG 2, ECG 2 (ERCOT hold, PUC 12-17), MTRN 2 (NDAA pending), ALB 2 (China refinery sale exploration), EXPE 4 (one downgrade);
   - **moved away:** MCY 3 and 4, EXPE 2, SM 3;
   - **met:** none on a thesis criterion beyond NRIX's already-routed exit.
6. **Time to resolution:**
   - The 11 legacy tranches run to 2027-01-15, and AZO, ALB and CYTK to 2027-02-07. Mechanics are D1/D2's.
   - Thesis-specific resolution risk: SM's and RVMD's decisive observables (February guidance; Q4 sales) fall after the time exit, so these tranches resolve on tape, not on thesis evidence. ANDE's Harvestone close may land in-window.

## WHAT W4 OWES ON THIS FILE

- **No `WEEKLY-THESIS-ACTION` flag.** Nothing for D2 to revalidate or convert as a weekly thesis action.
- **One further-research recommendation (ANDE)**, with its gap named above: an authoritative board-crush series for 12-01 to date and the duration test for criterion 4. It is a research referral, not a trade action.
- **MCY is cleared back to hold.** Its W49 referral was consumed by D2's 12-07 checkpoint `a907b18e`.
- **IRTC, ARQT and NRIX exits are D2's** (staged 12-15); nothing for W4.
