2026-12

# Monthly D Position Deep-Dive — December 2026 cycle (review window 2026-11-01 → 2026-12-06)

**IMMEDIATE-ACTION flag: NONE.** No D position shows material thesis invalidation. Across **8 names and 12 tranches** there are **34 at-entry criteria** (AMZN 5, GOOGL 5, DIS 5, RTX 6, UBER 4, ISRG 4, TSM 3, GEV 2). **Zero are breached.**

**All eight recommendations are HOLD.** There are no exits, no completions and no "further research" deferrals.

**Run context: an OPS2 inline catch-up.** M3's own cron (`0 14 1 * *`) did not produce a run on 2026-12-01, so this cycle was executed inline by OPS2 (the catch-up executor) on 2026-12-06 under M3's own slice, run-logged as M3 for 2026-12-06. Nothing in the method changed because of that.

The two names that had not printed last cycle both printed inside this window, and both cleared every quarterly criterion:

| Name | Report date | Headline reading |
|---|---|---|
| UBER | Q3, 11-04 | Gross Bookings +20% cc; adj. EBITDA 5.0% of GB (+50bp YoY); Uber One ~55M |
| DIS | FQ4 FY26, 11-17 | SVOD op. margin 13.6%; FY26 adj. EPS +18%; FY26 buybacks $9.0B |

The month's substantive outputs:

1. **DIS c4 (metric immutability) is now pre-announced to fail, about May 2027.** On the 11-17 call Disney said it "do[es] not plan to continue providing" SVOD operating income. FQ4 still conformed, so c4 reads 0 of 2 non-conforming quarters today; under Strategy D's metric-immutability clause the thesis auto-invalidates on the **second** non-conforming quarterly report — FQ1 FY27 (~Feb 2027) then FQ2 FY27 (~May 2027). c1 (SVOD margin < 8%) also becomes untestable from FQ1 FY27 (F-20).
2. **Fundamentals and price diverged again, the other way round on two names.** DIS +17.2% and RTX +3.4% on the window (10-29 mark → 12-04), while TSM −17.0% and GEV −11.6% fell on the AI/semis selloff, the BIS remote-access rule, the Section 301 proposals and a sell-side oversupply call — none of them a criterion (F-19).
3. **GEV completion leg (ii) is now computable and is far from met.** Q4'25 organic orders were +65% (Q4'25 8-K Ex.99), so the trailing four quarters read +65 / +71 / +88 / +96% (≈ +81% weighted, approximate). Leg (i) backlog is still $197B (Q3); management expects > $200B at the 2027-01-27 print. No completion call is owed (F-1).
4. **The F-18 GOOGL information gap is partly closed.** The Q3 call ranks AI Mode's lower monetization third among Search's deceleration drivers, behind FX and vertical effects. Rev 55 stays forward-only.

---

## Span covered

`state.routine_catchup_window` gives M3 `window_start_ts` = 2026-11-01 14:27 UTC (M3's own last completion) and `window_days = 35.58`. That is below the 1.5× monthly lookback, so no `CATCHUP[...]` token is due and no missed-month sub-sections are owed: the only month inside the window is **November 2026**, plus 2026-12-01 → 12-06. The research window is **2026-11-01 → 2026-12-06**.

**Same-day double-run guard: clear.** `ops.run_log` had no M3 row of any status for 2026-12-06 before work began.

**Scope is roster-derived.** In `strategy/roster.yaml`, A, B, C and E are `reactive` and **D alone is `long_horizon`**. Scope is exactly D, unchanged.

---

## Book state

**The D book is unchanged: 8 names, 12 tranches, no opens or closes in the window.** `state.current_positions` holds 26 open rows in total; the 12 Strategy D rows are below (the other 14 are Strategy B and are out of this routine's scope).

| Name | Tranches | Shares | Cost basis | Mark (12-04) | Market value | Unrealized | % of D book | Window Δ mark (10-29 → 12-04) | Recommendation |
|---|---|---|---|---|---|---|---|---|---|
| **GEV** | 1 (08-03) | 0.1244 | $120.656 | $785.17 | $97.675 | −$22.981 (−19.05%) | 18.73% | −11.6% | HOLD |
| **DIS** | 2 (05-07, 08-05) | 0.7244 | $77.308 | $130.03 | $94.194 | +$16.886 (+21.84%) | 18.06% | +17.2% | HOLD |
| **AMZN** | 2 (07-09, 07-30) | 0.3464 | $88.237 | $254.52 | $88.166 | −$0.071 (−0.08%) | 16.91% | +4.4% | HOLD |
| **GOOGL** | 2 (07-09, 07-26) | 0.2577 | $87.823 | $285.39 | $73.545 | −$14.278 (−16.26%) | 14.10% | +0.6% | HOLD |
| **TSM** | 2 (07-21, 07-29) | 0.1550 | $64.013 | $358.41 | $55.554 | −$8.460 (−13.22%) | 10.65% | −17.0% | HOLD |
| **ISRG** | 1 (07-20) | 0.1091 | $38.132 | $421.63 | $46.000 | +$7.868 (+20.63%) | 8.82% | −6.0% | HOLD |
| **UBER** | 1 (07-09) | 0.5156 | $37.746 | $64.56 | $33.287 | −$4.459 (−11.81%) | 6.38% | −1.8% | HOLD |
| **RTX** | 1 (04-27) | 0.1601 | $28.321 | $206.26 | $33.022 | +$4.701 (+16.60%) | 6.33% | +3.4% | HOLD |
| **Total** | 12 | | **$542.24** | | **$521.44** | **−$20.79 (−3.83%)** | 100% | | |

Marks are `state.daily_marks_curated` (IBKR connector) 2026-12-04, the latest completed session. The $521.44 book value reconciles to the cent with `analytics.factor_cluster_exposure.book_market_value` (F-9).

---

## Cross-cutting findings

Numbering continues the prior series. F-20 is new. F-1, F-5, F-7, F-9, F-12, F-16, F-17, F-18 and F-19 are updated.

### F-20 (NEW). DIS: SVOD operating income is being withdrawn — the metric-immutability clock is pre-announced

**What changed (primary).** Disney's FQ4 FY26 8-K Ex-99.1 (2026-11-17) and the call: from FQ1 FY27, Consumer Products moves into Entertainment, Entertainment adds three revenue lines (SVOD; Content & IP; linear plus vMVPD), and — CFO Hugh Johnston — "We no longer believe the supplemental disclosure of SVOD operating income reflects this segment focus and strategy. Accordingly, we do not plan to continue providing this disclosure going forward." SVOD **revenue** stays.

**What it does to the criteria.**

- **c4 (metric immutability, SVOD in its current 8-K Ex-99.1 form):** NOT BREACHED today — FQ4 conformed, 0 of 2 non-conforming quarters. Strategy D's clause (a) auto-invalidates on the release of the **second** non-conforming quarterly report. If Disney follows through, that is FQ2 FY27, about **May 2027**. That falls after the DIS:05-07 tranche's LTCG date (2027-05-08) and before the DIS:08-05 tranche's (2027-08-06).
- **c1 (SVOD op. margin < 8% for 2 consecutive quarters):** reads 13.6% for FQ4 (FY26 11.5%); it becomes **CANNOT ASSESS from FQ1 FY27**, because its input is discontinued.

**Disposition.** No criterion is breached, so nothing is owed to M4 this cycle and no recommendation changes. This is recorded now so the mechanical trigger is anticipated rather than discovered: M3's FQ1 FY27 cycle (~March 2027) must record the first non-conforming report, and the FQ2 FY27 cycle (~June 2027) must call the auto-invalidation if the disclosure has not returned. Whether to act before the mechanical trigger is a policy question for the strategy's own rules, not a criterion breach, and this file does not decide it.

### F-19 (updated). Fundamentals and price: the divergence persisted, with different names on each side

`perf.strategy_daily` (D, as of 2026-12-04): **deployed unit value 1.016** (1.033 last cycle; peak 1.106), **drawdown −8.16%** (−6.66%), `excess_vs_sgov` **−0.67%** (+1.37%), 155 deployed days, 1 closed trade.

**What moved the book.** The window's largest moves were sentiment and policy, not prints:

| Name | Window Δ | Driver cited (worker sources) |
|---|---|---|
| TSM | −17.0% | 11-05 AI selloff after the midterm sweep (−10.8%); 11-16 BIS remote-access rule filed (−6.3%); 11-20 Nvidia accounting/SEC report (−9.5%); Section 301 proposals; 12-04 OpenAI revenue-miss report |
| GEV | −11.6% | SoftBank Ohio procurement revision (11-10); data-center policy risk; AI selloff (11-20 low $699.33); 12-04 Redburn downgrade on turbine oversupply (−6.7%) |
| DIS | +17.2% | FQ4 beat and FY27 guide; 11-25 preliminary injunction for ABC against the FCC |
| RTX | +3.4% | S&P upgrade to A- (11-13); FY26 guide reaffirmed (11-10); F135 sustainment award (12-04) |

**Disposition is unaffected and must stay so.** Every one of these moves sits on Strategy D's "Not exit-triggering" list (short-term adverse price moves; results that don't bear on the multi-year thesis). The same alpha caveat as last cycle applies: with 155 deployed days and one closed trade, any annualized alpha reading is noise, and no kill flag fired.

**Routing:** M4 / M5 context only. No kill trigger fired, no queue item is owed.

### F-18 (updated). GOOGL: the AI-summary language is in the Q3 call, ranked third

The Q3 call transcript (10-28, abc.xyz) attributes Search's deceleration first to **FX**, second to **vertical effects** (APAC retail after the EU de-minimis change; a World Cup pull-forward into Q2), and third to "the strong growth in AI Mode queries ... because of the lower monetization we were seeing in AI Mode". Google is scaling ads in AI Overviews and AI Mode. Paid clicks +8% (Q1/Q2 +13%), CPC +4% (sec-api.io analysis of the 10-Q). The 10-Q gives no separate AI-surface revenue line. **Gap remaining:** the 10-Q MD&A text itself was not read directly. Rev 55 is forward-only; nothing changes for the open tranches.

Also closed: the **$8.7B equity-securities loss** behind last cycle's "rising operating income, falling EPS" is an unrealized mark on Alphabet's SpaceX stake (CFO on the call; 10-Q line −$8.66B) — non-operating.

### F-17 (updated). Breach-status backfill: zero backlog, duty discharged for this cycle

`state.current_positions` shows **0 of 12** D tranches with `breach_status = 'NOT_ASSESSED_BY_THIS_BACKFILL'` (seven read `UNBREACHED`, five carry their own entry-time assessment). **No `events.position_events` write is owed this cycle, and none was made.**

### F-16 (updated). Rates moved back up

Pinned month-end (FMP `treasury-rates`, from = to = 2026-11-30; FRED DGS10/DGS2 agree): **10Y 4.93, 2Y 4.74, spread +0.19** (October 4.94 / 4.56 / +0.38). By 12-03 the 10Y was **5.08** (FRED), with a December hike ~95% priced. The curve flattened 19bp over the month. **Not exit-triggering for any position.** No D thesis carries a rate criterion.

### F-12 (updated). Sector-cap reading: Communication Services is back above 30% at market

Readings on market value / cost against D's book ($521.44 at market, $542.24 at cost):

| Sector | Names | Market value | Cost |
|---|---|---|---|
| Communication Services | GOOGL, DIS | **32.17%** | **30.45%** |
| Industrials | GEV, UBER, RTX | **31.45%** | **34.44%** |
| Consumer Discretionary | AMZN | 16.91% | 16.27% |
| Information Technology | TSM | 10.65% | 11.81% |
| Health Care | ISRG | 8.82% | 7.03% |

Communication Services crossed back above 30% at market on DIS's +17%. **The adjudication is unchanged** (W5 FIX, commit `4c8d06d`): Entry criterion 5 is entry-scoped, so no exit is triggered or available; nothing is blocked, because D is DO-NOT-ACTIVATE and capital-disabled; Q2 carries the denominator caveat. Nothing is owed.

### F-9 (updated). The AI-capex cluster (`analytics.factor_cluster_exposure`, cluster `AI_CAPEX`, as of 2026-12-06)

| Field | D row | ALL row |
|---|---|---|
| `cluster_tickers` | AMZN, GEV, GOOGL, TSM | AMZN, GEV, GOOGL, TSM |
| `cluster_market_value` | **$314.94** (cost $360.73) | $314.94 |
| `book_market_value` | $521.44 | $4,460.29 |
| `cluster_share_of_book_pct` | **60.40%** | 7.06% |
| `account_nav` | $10,929.93 | $10,929.93 |
| `cluster_share_of_account_pct` | **2.88%** | **2.88%** |
| `latest_mark_date` | 2026-12-04 | 2026-12-04 |
| `names_missing_mark` | 0 | 0 |

The ALL row now differs from the D row because Strategy B holds positions (B's AI_CAPEX row is empty: zero cluster names). My recompute from the tranche table gives $314.94 and 60.40%, reconciling to the cent. **VOO/SGOV park look-through is excluded** by the view's definition; no account-wide estimate including VOO's index weight is attempted. **Record-only: no threshold, no alert, no block.**

**Why the share fell from 63.19%:** price — TSM −17.0%, GEV −11.6% against DIS +17.2%. **Financing evidence sharpened again** (record only, no criterion tests it): AMZN priced a **$13.0B 0.75% convertible** on 12-01 (8-K 12-04), its first since the dot-com era, after ~$97B of 2026 bonds; total debt $294.7B (+93% YoY) and TTM FCF −$42.4B (10-Q via iFAST); GOOGL purchase commitments $924.4B and ~$62B of new equity in 9M26 with no buybacks; the ECB's 11-18 Financial Stability Review flagged > $4T of off-balance-sheet hyperscaler commitments.

### F-7 (updated). Correlation recompute

This is the monthly post-entry recompute required by Entry criterion 5 (rev 28).

**Source.** IBKR `get_price_history` (`step_count=253`, `ONE_DAY`, regular trading hours only), from this session's M2 bar pull, which included the eight D names for this purpose. The common date set is 2025-12-04 → 2026-12-04; the window used is the latest 251 common closes, 2025-12-05 → 2026-12-04, so **n = 250 returns** on all 28 pairs. Every 2026-12-04 close matches `state.daily_marks_curated` (AMZN 254.52, DIS 130.03, GEV 785.17, GOOGL 285.39, ISRG 421.63, RTX 206.26, TSM 358.41, UBER 64.56).

```
         AMZN     DIS     GEV   GOOGL    ISRG     RTX     TSM    UBER
  AMZN  1.000   0.213   0.208   0.621   0.287   0.032   0.347   0.275
   DIS  0.213   1.000  -0.093   0.210   0.372   0.100   0.077   0.341
   GEV  0.208  -0.093   1.000   0.208  -0.014   0.184   0.648  -0.083
 GOOGL  0.621   0.210   0.208   1.000   0.258   0.038   0.368   0.227
  ISRG  0.287   0.372  -0.014   0.258   1.000   0.151   0.113   0.297
   RTX  0.032   0.100   0.184   0.038   0.151   1.000   0.062   0.078
   TSM  0.347   0.077   0.648   0.368   0.113   0.062   1.000   0.133
  UBER  0.275   0.341  -0.083   0.227   0.297   0.078   0.133   1.000
```

- **Above 0.6: GEV–TSM 0.648** (0.620 last month) and **AMZN–GOOGL 0.621** (0.597 — it crossed 0.6 this month). Both are AI-capex cluster pairs (F-9). Under Rev 35, bucket membership is informational only.
- **Above the 0.7 post-entry emergent threshold: none.**
- **Mean pairwise correlation is 0.202** (0.181 last month): November's common-factor selloff lifted most pairs slightly. RTX remains uncorrelated with everything (all |r| ≤ 0.184).

**Caveats.** At n = 250 the 95% CI half-width on r is about ±0.06–0.07, so neither 0.648 nor 0.621 is distinguishable from last month. Transcription control: the bar files were written by scripted copy with count assertions, and the population-wide anchor check (M2) matched every pair ticker's 2026-10-30 close against the prior edition's independent pull; the eight 12-04 closes match the warehouse. Pure-Python Pearson on log returns; whether the IBKR prices are dividend-adjusted is unknown.

### F-1 (updated). Completion criteria: GEV leg (ii) is now measurable and far from met

- **Leg (i), backlog ≥ $200B:** $197B at Q3 ($104.1B equipment + $92.7B services). Management reiterated > $200B in Q4 and guided ≥ $250B by end-2027 (Goldman Sachs Industrials conference, 12-03). **NOT MET**; testable at the 2027-01-27 print.
- **Leg (ii), trailing-4Q organic orders growth ≤ 25%:** now computable. Q4'25 organic orders **+65%** (Q4'25 8-K Ex.99, SEC 2026-01-28), then +71%, +88%, +96%. Weighting by prior-year quarterly orders ($13.2B, $10.2B, $12.4B, $14.6B from the 4Q'25 deck) gives about **+81%** (worker arithmetic, approximate: organic rates applied to reported bases). **NOT MET, far.**

Completion requires both legs, so GEV is **not a completion candidate**. No completion call is owed to M4.

### F-5 (updated). Source reliability this cycle

Primary sources carried every criterion reading that changed: Uber's Q3 release and 10-Q (11-04), Disney's 8-K Ex-99.1 (11-17), TSMC's October revenue release (11-10), the GEV and RTX 8-Ks, the Anthropic S-1/A (11-02, 11-10) for the AMZN/GOOGL counterparty commitments, Federal Register 2026-23529 for the BIS rule, and the Senate defense explanatory statement for RTX c6. Secondary-only items are marked as such in the sections below (prices from quote sites were cross-checked against `state.daily_marks_curated`; they agree on every 11-30 and 12-04 close). One RTX item (an ETDefence "$22.9B Tomahawk" story dated 12-05) was discarded as misdated/recycled.

---

## Per-position deep-dives

Each section: thesis status, driver check, developments in the window, the invalidation-criteria table, sector context, and the recommendation. Every criterion is the at-entry criterion as recorded in last cycle's file; none was re-derived or re-stamped.

### GEV — GE Vernova · 1 tranche · HOLD

**Thesis (Subtype B, total-company organic orders growth on AI-datacenter and electrification power demand): intact and strengthening on fundamentals.** No GEV filing landed in the window; the new information is the 12-03 Goldman Sachs conference.

**Drivers — progressing.** Q4 gas-contract outlook raised to **15–20 GW** (from ≥ 13 GW); gas equipment under contract expected **≥ 150 GW by end-2027** (≥ 90 GW firm), which management says sells deliveries out through 2032; new gas contracts priced 10–20% above end-2025 like-for-like; > 400 new machines installed, 30 GW/yr capacity for 2030 on track; a 6 GW HVDC project for PowerGrid India booked (press release 11-06). 2026 revenue ≥ $47B; 2027 FCF > 100% of EBITDA; Capital Markets Day spring 2027.

**Developments.** The $10B → $20B buyback increase is confirmed in the primary Q3 8-K ($10.1B remaining). **Negative:** SoftBank booked a $3.7B loss on 11-10 after revising Ohio data-center procurement; GEV said no financial impact, and at the conference sized the contract at just under 8 GW with > 50% of cash collected and shipments in 2028–29. It weakens the "reservations ≈ orders" argument (58 of 122 GW under contract were reservations at Q3). Rothschild & Co Redburn downgraded to Neutral on 12-04 (target cut, oversupply into the 2030s).

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| Inv | Organic orders growth < 15% YoY for 2 consecutive quarters | No new quarter (Q3 +96%); Q4 gas contracts guided above plan | **NOT BREACHED** (0 of 2) |
| Imm | Organic-orders disclosure lapses in comparable form for 2 consecutive quarters | No new filing; Q3 disclosed in the same form | **NOT BREACHED** |
| Comp (i) | Backlog ≥ $200B | $197B (Q3); > $200B expected in Q4 | NOT MET |
| Comp (ii) | Trailing-4Q organic orders growth ≤ 25% | ≈ +81% (65 / 71 / 88 / 96) | NOT MET (far) |

**Watch at the 2027-01-27 print:** Q4 organic orders against the 15% floor; backlog against $200B; firm orders versus reservations within the 15–20 GW; any reservation cancellations (the first test of the oversupply thesis).

**Recommendation: HOLD.** Both criteria clear; not a completion candidate; the −11.6% move is not exit-triggering.

### DIS — Walt Disney · 2 tranches · HOLD

**Thesis (streaming profitability + EPS-growth framework + buyback execution): intact on fundamentals; the SVOD measurement basis is being withdrawn (F-20).**

**FQ4 FY26 (11-17, 8-K Ex-99.1, primary).** Revenue $25.947B (+16%); total segment OI $4.970B (+43%; +29% ex-53rd week); adj. EPS $1.77. SVOD OI **$824M** (from $402M; ~$160M from the 53rd week), **margin 13.6%**, SVOD revenue $6.05B (+19%). Segments: Entertainment $1.327B (+92%), Sports $1.393B (+53%), Experiences $2.250B (+20%; domestic +36%, international −7%). FY26: revenue $102.3B, segment OI $19.73B (+12%), adj. EPS $7.02 (+18%; ~+16% ex-53rd week), FCF $10.57B, buybacks **$9.0B**; dividend +33% to $2.00. FY27 guide: double-digit adj. EPS growth ex-53rd week, segment OI ~+8%, capex ~$9B, FCF ~$11B, buybacks ~$9B.

**Other.** 11-25: Judge AliKhan (D.D.C.) denied the FCC's motion to dismiss and granted ABC a partial preliminary injunction against early license-renewal action (memorandum opinion, 2026cv2902-72). No management change beyond the settled CEO (D'Amaro) / CFO (Johnston) team.

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | SVOD op. margin < 8% for 2 consecutive quarters | FQ4 13.6%; FY 11.5%; 0 of 2 | **NOT BREACHED** (CANNOT ASSESS from FQ1 FY27) |
| 2 | FY26 adj. EPS growth guide cut to ≤ 6% | FY26 printed +18% (+16% ex-53rd week); never cut | **NOT BREACHED** (test complete) |
| 3 | Buyback below run-rate, or a suspension 8-K | FY26 $9.0B vs ≥ $9B; FY27 ~$9B; no suspension | **NOT BREACHED** |
| 4 | Metric immutability (SVOD OI in current Ex-99.1 form) | FQ4 conformed; discontinuation announced | **NOT BREACHED** (0 of 2; pre-announced, F-20) |
| 5 | ESCALATION: FCC final order **and** a Disney material-adverse 8-K | No final order; court ruled for ABC; no adverse 8-K | **NOT ENGAGED** |

**Price.** 10-30 $110.94 → 11-30 $128.59 (+15.9% in November); print reaction −1.5% on 11-17, +4.6% on 11-18. The +4.2% on 11-04 has no cause found.

**Recommendation: HOLD.** Next test FQ1 FY27 (~Feb 2027), which is also the first non-conforming report for c4.

### AMZN — Amazon · 2 tranches · HOLD

**Thesis (Subtype B: AWS growth, margin and backlog, anchored by AI-lab commitments): intact; the anchor-commitment evidence strengthened.**

**Drivers.** re:Invent (11-30 → 12-04): Trainium3SR, P7 Vera Rubin instances, Trainium4 ahead of targets (production 2H27), ~2M more NVIDIA GPUs in 2027–28. **Anthropic S-1/A (SEC, 11-02 and 11-10): a minimum $110.0B Amazon commitment, May 2026 → April 2036, take-or-pay with true-up, cancellable only on Amazon's uncured breach.** OpenAI expanded its AWS partnership at re:Invent. No reductions found.

**Developments.** $13.0B 0.75% convertible due 2030 priced 12-01 (8-K Ex.99.2, filed 12-04), ~30% premium; total debt $294.7B, debt/EBITDA 1.60x, interest coverage 23.3x, capex ~$220B in 2026 and "meaningfully more" in 2027, contractual commitments $883.6B (10-Q via iFAST, secondary). 10-year spread ~86bp (IG) — not priced as stress. EU DMA: AWS/Azure reported set for cloud-gatekeeper designation (Reuters 11-30); no final decision found. FTC monopolization trial still set for 2027-03-29; the ads-auction case does not touch AWS.

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | AWS YoY < 18% for 2 consecutive Q | No new quarter (Q3 +39.3%) | **NOT BREACHED** |
| 2 | AWS op. margin < ~30% for 2 consecutive Q | No new quarter (Q3 38.7%) | **NOT BREACHED** |
| 3 | AWS backlog falls sequentially for 2 consecutive Q | No new quarter (Q3 ~$578B) | **NOT BREACHED** |
| 4 | Anthropic/OpenAI commitments cut or churned | Anthropic ≥ $110B take-or-pay disclosed; OpenAI expanded | **NOT BREACHED** |
| 5 | AWS segment reporting restructured for ≥ 2 Q | No filing since 10-30 | **NOT BREACHED** |

**Watch items (not criteria):** financing escalation (convertible, ~$80B secured facility from 2027, falling coverage); data-center regulation after the midterm sweep (Goldman: 45% of planned US capacity at risk) — a real, unquantified multi-year capacity-supply risk no criterion covers.

**Price.** 10-30 $240.35 → 11-30 $258.74 (+7.6%) against a falling Nasdaq.

**Recommendation: HOLD.**

### GOOGL — Alphabet · 2 tranches · HOLD

**Thesis (Subtype B: Google Cloud growth, margin and backlog; structural-remedy risk bounded): intact.**

**Drivers.** TPU 8tx/8i Max launched 11-09 ("nearly 100" TPU customers); Anthropic S-1/A shows **≥ $121.3B** to Google Cloud (April 2026 → July 2033, take-or-pay, non-cancellable), up from $114.5B in the 10-26 S-1; Oracle to host TPUs from 2027.

**Remedies.** Ad-tech (E.D. Va.): the 10-02 joint proposed final judgment is still not entered as of a 12-03 docket re-check (secondary); remedies are behavioural, six-year term. Search (D.C. Cir. 26-5023): briefing complete, argument not scheduled. EU: AG Kokott (11-12) recommended remanding the AdSense fine annulment (fine-only, non-binding). No new DMA decision.

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | Cloud revenue YoY < 20% for 2 consecutive Q | No new quarter (Q3 +102.6%) | **NOT BREACHED** |
| 2 | Cloud op. margin contracts for 2 consecutive Q | No new quarter (Q3 36.2%, expanding) | **NOT BREACHED** |
| 3 | Cloud RPO falls sequentially for 2 consecutive Q | No new quarter ($560.8B); Anthropic minimum rose to $121.3B | **NOT BREACHED** |
| 4 | Adverse structural remedy | Ad-tech behavioural, judgment not entered; search appeal pending; EU fine-only | **NOT BREACHED** |
| 5 | Cloud reported comparably for ≥ 2 Q | No filing since 10-28 | **NOT BREACHED** |

**Price.** 10-30 $279.84 → 11-30 $295.16 (+5.5%, all of it on 11-30: +7.35% on Morgan Stanley's buy-list addition and the AI rebound); 52-week closing low $265.29 on 11-20.

**Recommendation: HOLD.** Next tests: entry of the ad-tech final judgment; Q4 print in early February.

### TSM — Taiwan Semiconductor · 2 tranches · HOLD

**Thesis (AI/leading-edge foundry demand, margin, node leadership): intact; the business accelerated while the price fell.**

**Developments.** October revenue NT$586.89B, **+59.7% YoY**, an all-time monthly record (TSMC release 11-10). N2 credited for the ramp. Arizona: Fab 5 groundbreaking 12-04 (total stays $265B, TSMC clarification); Fab 2 (N3) volume Q3 2027; a $22.6B Texas campus filing. **BIS "Addressing Remote Access to Advanced Semiconductors"** (Federal Register 2026-23529, effective 11-19) closed the foundry exemption for unapproved designers; TSMC halted ≤ 16nm orders for some Chinese designers without licenses (Reuters 11-19) — the affected revenue is not quantified. **Section 301 proposals (USTR 11-25):** up to 15% on Taiwan goods (25% alternative); final decision in 2027; semiconductor carve-outs unknown. Taiwan: a large unannounced PLA exercise in early November and 294 air sorties in November (2026 high); no blockade or kinetic incident. Last cycle's open gap is closed: the 10-30 −5.9% was a sector-wide selloff on Intel's guidance, with no TSMC-specific cause.

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | GM < 55% OR USD revenue YoY < 15% for 2 consecutive Q | No new quarter; October +59.7% YoY (NT$); Q4 guide ~+58% USD, GM 65–67% | **NOT BREACHED** |
| 2 | N2/A16 ramp pushed out OR sub-7nm share declines for 2 consecutive Q | No new quarter (sub-7nm 79%); N2 ramping; no A16 pushout reported (A16 date still not primary-confirmed, second cycle) | **NOT BREACHED** |
| 3 | Structural AI-capex reset | Sentiment reset, no capex cuts; Nvidia guided up | **NOT BREACHED** (watch) |

**Price.** 10-30 $406.13 → 11-30 $365.37 (−10.0%); 12-04 $358.41. Key days: 11-05 −10.8%, 11-16 −6.3%, 11-20 −9.5%, 11-23 +14.1% (Huang reinstated).

**Watch items (not criteria):** the China share hit by the BIS rule; the final Section 301 rate; Taiwan contingency risk; November revenue (12-10).

**Recommendation: HOLD.**

### ISRG — Intuitive Surgical · 1 tranche · HOLD

**Thesis (procedure growth, placements, recurring-revenue attach): intact; competition stepped up without displacement.**

**Developments.** Medtronic Hugo won FDA clearance for upper-abdominal general surgery, inguinal hernia and appendectomy (~3.5M US procedures/yr; press release 11-17), targeting > 250 cumulative installs by April 2027. **J&J announced the first commercial Ottava installation, at Memorial Hermann-Texas Medical Center** (press release 11-19) — the first named IDN win for a rival, at a former trial site. Against that: 12,094 da Vinci systems installed. The $450M antitrust settlement's preliminary-approval motion was filed 11-20 (hearing 2027-04-01). A Chennai manufacturing plant was announced. Board addition effective 2027-01-01 (8-K 11-02).

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | Procedure growth < 10% YoY for 2 consecutive Q | No new quarter (Q3 +14%) | **NOT BREACHED** |
| 2 | Placements decline YoY for 2 consecutive Q | No new quarter (Q3 546 vs 427) | **NOT BREACHED** |
| 3 | Recurring revenue decouples down from procedures | No new quarter; the China instrument price cut is live from November | **NOT BREACHED** (watch Q4) |
| 4 | A competitor displaces da Vinci at named large IDNs | First named rival install (Ottava at Memorial Hermann-TMC); no da Vinci removal or replacement found | **NOT BREACHED** (closest call this cycle) |

**Price.** 10-30 $432.01 → 11-30 $428.83 (−0.7%); +9.4% on 11-04 (post-midterm health-care rally), −10.0% in the week of 11-16 (macro, no company news).

**Recommendation: HOLD.** Next test: Q4 print (~2027-01-28), with 2027 guidance. For c4, track named Hugo/Ottava installs and any IDN fleet replacement.

### UBER — Uber Technologies · 1 tranche · HOLD

**Thesis (Gross Bookings growth, margin expansion, Uber One flywheel): intact; volume is decelerating and AV competition intensified.**

**Q3 (11-04, release + 10-Q, primary).** GB $59.82B, **+20% cc** (Q2 +22%); trips +16%, MAPCs 215M (+14%); revenue $14.77B (+10%; UK model change −8pts); adj. EBITDA $2.963B (+31%), **5.0% of GB vs 4.5%**; Mobility margin a record 8.0%; Q3 FCF $2.535B, TTM $10.42B; Uber One ~55M. Q4 guide GB $63.25–65.25B (+18–22% cc), adj. EBITDA $3.13–3.23B. Delivery Hero: ~87.13% secured at the 11-24 acceptance close; closing H2 2027.

**AV.** Zoox live on Uber in Las Vegas (11-16); Nuro/Lucid driverless testing (Bay Area launch Q1 2027); Motional driverless rides planned. **Negative:** Waymo ends Uber exclusivity in Austin and Atlanta in January 2028 with its own app (Bloomberg 11-04) — the clearest disintermediation signal so far; Tesla's Texas fleet growing.

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | GB cc YoY < ~15% for 2 consecutive Q | Q3 +20%; Q4 guide 18–22% | **NOT BREACHED** |
| 2 | Adj. EBITDA % of GB contracts YoY for 2 consecutive Q | 5.0% vs 4.5% (+50bp) | **NOT BREACHED** |
| 3 | Uber One stalls or declines sequentially | ~55M vs "more than 50M" (9-10); exact Q2 count not found | **NOT BREACHED** |
| 4 | GB disclosure structurally changes | Reported as before; definition footnote unchanged | **NOT BREACHED** |

F-14's testability question for c2 is resolved: adj. EBITDA as % of GB is still explicitly disclosed.

**Price.** 10-30 $65.25 → 11-30 $65.84 (+0.9%); print +4.9% on 11-04, given back on 11-19/20 (tech selloff, AV worries).

**Recommendation: HOLD.** Next test: Q4 print (~Feb 2027).

### RTX — RTX Corporation · 1 tranche · HOLD

**Thesis (commercial aftermarket + GTF fleet recovery + defense backlog): intact.**

**Drivers.** 9M commercial aftermarket +16% organic; GTF aftermarket sold out through 2027; PW1100 MRO output +35% in Q3 (Baird conference transcript, 11-10, company-hosted). GTF Advantage entered service in October with United; powder-metal compensation accrual down to $0.2B at 09-30 (from $0.7B). Defense: ~$70B of munitions framework agreements converted to undefinitized contracts; $2.5B F135 sustainment award (12-04); SLCM-N development agreement (11-24). **S&P upgraded RTX to A- on 11-13.** FY26 guide reaffirmed 11-10: sales $97.0–97.5B, adj. EPS $7.65–7.75, **FCF $9.0–9.2B**.

| # | Criterion | Fresh reading | Status |
|---|---|---|---|
| 1 | Airbus damages ruling > $2B | No ruling or quantum disclosed | **NOT BREACHED** |
| 2 | New powder-metal-style quality event with > $1B charge | Accrual $0.2B; no new event | **NOT BREACHED** |
| 3 | GTF Advantage EIS slips beyond Q1'27 | Entered service October 2026 | **NOT BREACHED** (resolved) |
| 4 | Backlog declines for 2 consecutive Q | No new quarter ($268B → $289B → $340B) | **NOT BREACHED** |
| 5 | FY26 FCF guide < $7.5B | $9.0–9.2B reaffirmed | **NOT BREACHED** |
| 6 | FY27 defense procurement cut ≥ 10% YoY | Nothing enacted; CR at FY26 levels to 12-11; Senate bill recommends $285.6B procurement | **NOT BREACHED** |

**Watch items:** the 12-11 CR expiry and the Iran-war funding dispute; the Senate NDAA's limits on contractor buybacks/dividends; a Democratic Congress from 2027-01-03 writing FY28 — the main future channel for c6.

**Price.** 10-30 $199.80 → 11-30 $199.02 (−0.4%); 12-04 $206.26.

**Recommendation: HOLD.**

---

## Long-term tax treatment — full book

| Tranche | LTCG date | Days from 2026-12-06 | Unrealized at 12-04 mark |
|---|---|---|---|
| RTX:04-27 | 2027-04-27 | 142 | gain |
| DIS:05-07 | 2027-05-08 | 153 | gain |
| AMZN:07-09 | 2027-07-09 | 215 | gain |
| GOOGL:07-09 | 2027-07-09 | 215 | loss |
| UBER:07-09 | 2027-07-09 | 215 | loss |
| ISRG:07-20 | 2027-07-20 | 226 | gain |
| TSM:07-21 | 2027-07-21 | 227 | loss |
| GOOGL:07-26 | 2027-07-27 | 233 | loss |
| TSM:07-29 | 2027-07-30 | 236 | loss |
| AMZN:07-30 | 2027-07-31 | 237 | loss |
| GEV:08-03 | 2027-08-04 | 241 | loss |
| DIS:08-05 | 2027-08-06 | 243 | gain |

No thesis-completion signal suggests LTCG timing coordination this cycle. The one dated mechanical event on the horizon — DIS c4's earliest auto-invalidation (~May 2027, F-20) — falls after DIS:05-07's LTCG date and before DIS:08-05's.

---

## Summary of recommendations

| Name | Tranches | Recommendation | Criterion / gap cited |
|---|---|---|---|
| GEV | 1 | HOLD | Inv / Imm clear; completion legs NOT MET |
| DIS | 2 | HOLD | c1–c3 clear; c4 0 of 2 (pre-announced, F-20); c5 not engaged |
| AMZN | 2 | HOLD | c1–c5 clear |
| GOOGL | 2 | HOLD | c1–c5 clear |
| TSM | 2 | HOLD | c1–c3 clear |
| ISRG | 1 | HOLD | c1–c4 clear (c4 closest call) |
| UBER | 1 | HOLD | c1–c4 clear |
| RTX | 1 | HOLD | c1–c6 clear |

**Nothing for M4 to stage or defer:** no close call, no further-research call, no IMMEDIATE-ACTION flag.

## Items owned by a routine other than M4's exit path

- **DIS c4 clock (F-20):** M3's own FQ1/FQ2 FY27 cycles record and, if triggered, call it. No queue item is owed today because no criterion is breached.
- **Data-center regulation and hyperscaler financing (F-9, AMZN/GOOGL/GEV):** record-only; no criterion tests them.

## Method, and what this run did not do

- **Hosting.** Executed inline by OPS2 on 2026-12-06 under M3's slice (`task_plan/M3.md`), at full model fidelity; M3's same-day guard and run-logging ran in OPS2's orchestrating context first.
- **Sources.**
  - BigQuery for positions, marks, `perf.strategy_daily`, factor-cluster exposure and the catch-up window.
  - Four research sub-agents (two names each) on Parallel `web_search`/`web_fetch` against SEC EDGAR, issuer IR and reputable press: **39 web_search + 1 web_fetch = 40 calls**.
  - The F-7 correlation recompute reused M2's IBKR bar pull of this session (unmetered).
  - The orchestrator made no web call for M3.
- **Writes.** This file; `ops.run_log` start and end rows; `ops.web_calls` telemetry. **No `events.position_events` row** (F-17: zero backlog). No order, queue item or calendar event (M3 stages nothing).
- **Not done, deliberately:** no re-derivation or re-stamping of any criterion; no retroactive application of Rev 55.
- **Coverage gaps (stated):** GOOGL 10-Q MD&A and AWS 10-Q text not read directly; ad-tech docket via secondary re-check; GEV Q1/Q2'26 organic-order dollars (the +81% is approximate); RTX and GEV 10-Qs read via excerpts; Airbus damages quantum undisclosed; the Uber One Q2 count; DIS's 11-04 move; TSMC November revenue (due 12-10); the China revenue share hit by the BIS rule.
