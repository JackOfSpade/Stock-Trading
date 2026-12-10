2026-12-09
<!-- d1_scan_through_utc: 2026-12-10T05:00:00Z -->

# Daily Market Development Scan — session 2026-12-09 (Wed)

Scan window: 2026-12-08 15:30 MT → 2026-12-09 22:00 MT. The start is the prior `Daily.md` marker `2026-12-08T22:30:00Z`; git agrees (last Daily.md commit 2026-12-08T22:33:32Z). One session (Wed 12-09) is in the window; no gap.

**Hosted late.** D1's own 12-09 fire halted at pre-flight on an IBKR 503 (22:18Z). OPS2 ran this scan inline on 2026-12-10 (~04:20–06:00Z), so every source below was read after the 12-09 close. Downstream, D2 and D3 for 12-09 halted on the missing D1; they are left for OPS0's email, because D3 crafts orders.

SCAN MODE: **FULL for B**, which reads `ACTIVATE` (M4 2026-12-08 flip, read live from `state.current_regime`). The gated-name re-check already ran on 12-08, so it does not run again. A (DO-NOT-ACTIVATE), D (DO-NOT-ACTIVATE) and E (DO-NOT-ACTIVATE — PENDING div-E-202612-1) are GATED, and nothing was evaluated for them. C is `HYBRID ACTIVATE (FOMC-only)`, so only its carve-out class is evaluated.

- **Indices (closes).** SPY 724.36 → **724.75 (+0.05%)** (house series). S&P 500 7,258.07 (+0.01%), Nasdaq 24,063.38 (+0.16%), Dow 50,735.17 (−0.01%), Russell 2000 2,734.85 (+0.68%) (AP/CNBC). The flat close hides an intraday swing: stocks fell up to 1.4% on the hawkish dots, then recovered in the last hour.
- **Volatility.** VIX 21.83 → **20.73** (house series). Inside NORMAL.
- **What drove it.** A hawkish FOMC hike. Underneath, three themes moved:
  - Crypto rallied (bitcoin about +6%): MARA +16.5%, CIFR +14.7%, MSTR +8.9%, COIN +8.8%.
  - Memory and AI hardware rose: MU +11.1%, after its CHIPS Act buyback restriction expired, plus WDC and SNPS.
  - Software and cyber sold off: NET −7.0%, OKTA −6.7%, RBRK −8.5%, FROG −9.2%, MSFT −3.5%.
- **Rates, FX, gold.** 10-year 4.937% (−6.7 bp). 2-year about 4.765% (−6 bp). DXY 104.58 (−0.15%; intraday high 105.24). USD/JPY 161.03. Gold futures $3,858.8 (+1.5%).
- **Oil.** Brent (BZUSD, provisional same-evening read) **90.01 on 2026-12-09**, against 90.84 on 2026-12-08 in the same FMP series (−0.83). Reuters/CNBC attribute the fall to a large US crude and product stock build.
- **Breadth.** **56.88** for 12-09 (Barchart `$S5TH`, stamped 21:50 ET, settled), down from 57.28. See EQUITY-BREADTH OBSERVATION.

## TL;DR

- **Exits triggered: 1 — NRIX (B), invalidation_1.** Sanofi terminated the STAT6 collaboration target (12-08 after the close). No convergence target or time exit was hit. Kill flags are all FALSE.
- **New entry candidates: 15 (Strategy B thesis handoffs).** MBX, AVAV, CHWY, DNTH, NAVN, VAC, SNPS, NTRS, CNR, ORA, RIVN, NU, ATEN, PRGO and CMG. MOD is deal-pinned and excluded.
- **Add candidates: none.** 0 of 27 tranches flagged. NRIX was declined at the hard gate, and ARQT was already flagged on 12-08.
- **Watchlist changes: 1 — demote the 12-08 MOD B handoff.** Samsung's definitive all-cash offer at $267.35 now pins MOD.
- **Regime review: no D1 flag.** Gulf attacks continue inside the open structure, with no new qualifying shock and no resolution. Brent fell over the window.

Park: VOO-only pin verified

Paper book (J): 120 calls, 588/30 realized, net_mu -0.52%, ready=FALSE

## DEVELOPMENTS

### 1. Market-wide breaking events

- **FOMC, 12-09, 14:00 ET: +25 bp to 4.00–4.25%, a 12-0 vote.**
  - It is the second hike of 2026. The statement now says the action "will help support a timely return of inflation to the Committee's 2 percent goal."
  - Dots: the 2027 median rose to 4.6% from 4.1% (two more hikes); longer run 3.4% (was 3.2%). SEP: 2026 GDP 2.9%, 2027 core PCE 2.7%.
  - Warsh: inflation "has remained too high", but "I don't believe that the inflation situation is deteriorating"; no forward guidance.
  - Reaction: S&P fell up to 1.4% and then recovered to flat. The 2-year closed about 6 bp lower. DXY spiked to 105.2, then faded. Gold first fell about $68, then closed +1.5%.
  - Sources: Fed statement and Implementation Note (federalreserve.gov, monetary20261209a1), SEP table, presser transcript; MarketWatch/Morningstar; CNBC.
  - Bank of Canada also hiked, to 2.75%, and RBNZ to 3.00%.
- **Iran / Hormuz / Gulf (channel: US blockade of Iranian ports plus Iran's restriction of Hormuz). No ceasefire, settlement, blockade lift or reopening is in force.**
  - Attacks: the IRGC says a tanker hit a mine east of Hormuz on 12-08, after three on 12-07. The Qatari LNG carrier Umm Slal was struck on 12-07, and Qatar condemned it on 12-08. JMIC raised the Gulf of Oman threat level to "substantial".
  - Houthis: a drone hit a gas facility at Khamis Mushait (12-08), and a strike on Riyadh's Kingdom Tower injured 13 (about 21:00 ET, 12-08).
  - US: Bessent said the blockade and sanctions "will intensify", and Treasury added new sanctions on an Iranian oil-shipping network. Senate Democrats say they are near a deal to cut funding for offensive Iran operations; nothing is enacted.
  - Sources: Reuters via Euronext, Insurance Journal/Bloomberg, Xinhua, ABC, JINSA update 12-09, UANI.
  - Brent rose 1.0% on 12-08 and fell 1.16% on 12-09.
- **Nvidia.** The delayed 10-Q was accepted 12-09 at 16:41 ET (accession 0001045810-26-000101). Figures match the 11-17 release.
  - Disclosure controls were "not effective". A December 2025 grand-jury subpoena (Megaspeed) is newly disclosed, and SEC, DOJ and Commerce are all investigating.
  - A same-day 8-K cuts Huang's salary to $1 through FY2028. NVDA +2.3%.
- **US funding (the CR expires 23:59 ET Fri 12-11).** The House passed a stopgap to 2027-03-19 (344-74). A Senate procedural vote on the broader package failed 45-50. Nothing is enacted yet (Politico, NYT, The Hill).
- **Deals and regulation.**
  - Samsung agreed to buy Modexus (MOD) for $267.35 a share in cash, about $14.5B (12-08, 17:56 ET).
  - The SEC proposed broker-dealer crypto custody (12-08), and the Labor Department finalized its 401(k) alternatives rule (12-08).

No material bankruptcies, disasters or unscheduled enforcement actions found beyond the above.

### 2. Scheduled events that resolved in the window

- **Earnings (Nasdaq key-less calendar, ≥$2B).** Each is verified against the issuer's own release. EDGAR could not be reached this run (see the screen's `degraded_legs`).
  - **After the close 12-08, reacting 12-09:**
    - **SNPS** (16:05 ET, FQ4 FY26): revenue $2.612B vs about $2.56B; non-GAAP EPS $4.42 vs about $4.12. Backlog about $14B. FY27 revenue guide $11.10–11.20B. **+8.94%**.
    - **AVAV** (16:10 ET, FQ2 FY27): revenue $549.5M (+16%); adjusted EPS $0.89 vs about $0.42. Funded backlog $2.0B; FY27 guide raised. **+33.84%**.
    - **NAVN** (16:05 ET, FQ3 FY27): revenue +40%; first GAAP operating profit. FY27 guide $963–965M. **+17.70%**.
    - **LULU** (FQ3 FY26): revenue −9%, comps −13%; exiting footwear in 1H27. About −7.9%.
    - **GME** (FQ3): net sales $746.0M (−9.1%). About −6% pre-market.
    - **BRZE** (16:05 ET, FQ3 FY27): revenue $236.7M (+24%); non-GAAP EPS $0.17.
    - **CASY** (FQ2 FY27): EPS $5.95; FY27 EBITDA growth raised to +10–12%.
  - **Day-two reactions on 12-08 pre-open prints:** **WLY** −8.61%, **BRC** −6.90%, **SAIL** −8.59%.
  - **Pre-open 12-09:**
    - **CHWY** (07:05 ET, FQ3 FY26): net sales $3.375B vs $3.34B; adjusted EPS $0.39. FY guide raised; buyback +$1.25B. **+28.25%**.
    - **CPB** (FQ1 FY27): net sales $2.643B; adjusted EPS $0.45 vs $0.42; guidance reaffirmed. The close is not established (sources conflict).
  - **After the close 12-09 (these react 12-10, not this session):**
    - AVGO: revenue $35.44B vs $34.88B; Q1 guide $38.7B vs $37.2B; FY27 AI semiconductor outlook $125B. About +3% after hours.
    - ADBE: revenue $6.87B; FY27 revenue guide $27.90–28.10B vs about $29.0B. −3.7% to −8% after hours. It had already fallen 5.7% in the session on pre-print de-risking and the software selloff.
    - MTN: FY27 guide reaffirmed; pass units −12%.
    - KEN: PENDING, no release found.
- **FDA.** No novel approval dated 12-08 or 12-09 on FDA's own Novel Drug Approvals 2026 page (latest entry: 12-03). Non-novel approvals and CRLs were not checked.
- **Data events.**
  - **MBX** (07:00 ET 12-09): Phase 1 MBX 4291, once-monthly GLP-1/GIP, up to 10.6% weight loss at 12 weeks. **+64.07%**. A $400M offering followed after the close.
  - **DNTH** (07:00 ET 12-09): positive Phase 2 MoMeNtum (MMN). **+20.96%**. A $300M offering followed after the close.
  - **IONS**: positive Phase 3 ulefnersen (FUS-ALS).

### 3. Large single-name moves (FULL-mode screen, research-screen `6f1bc18e-0877-4355-a653-2149fddc28ae`)

**Population.** 2,093 US-listed names ≥ $2B from the key-less Nasdaq screener.
- 2,081 had dated 12-08 and 12-09 closes on the Nasdaq historical endpoint. The chart endpoint had no 4:00 PM ET point at this late fetch, so the dated historical bars served as discovery.
- 652 moved ≥2%. All 151 at or above 4.75% were checked; 8 preferred, CVR, warrant or duplicate-class listings were excluded.
- The remaining **143 were measured on IBKR daily bars**, with no unresolved names. The ~500 names moving 2–4.75% were not event-checked.

**Layer-2 passes at or above B's 5% floor: 15.** Each is listed with its IBKR closes, anchor and conviction.

| Name | Move | IBKR closes | Anchor (release) | Event | Conv. |
|---|---|---|---|---|---|
| MBX | +64.07% | 48.99 → 80.38 | 12-09 pre-open 07:00 ET | Ph1 obesity data | 75 |
| AVAV | +33.84% | 104.64 → 140.05 | 12-08 after close 16:10 ET | FQ2 beat, guide up | 75 |
| CHWY | +28.25% | 20.57 → 26.38 | 12-09 pre-open 07:05 ET | FQ3 beat, guide up | 75 |
| DNTH | +20.96% | 81.09 → 98.09 | 12-09 pre-open 07:00 ET | Ph2 MMN data | 75 |
| NAVN | +17.70% | 28.75 → 33.84 | 12-08 after close 16:05 ET | FQ3 beat, guide up | 60 |
| VAC | +10.50% | 109.19 → 120.66 | 12-09 pre-open 07:30 ET | Guidance raised, 2027 targets | 60 |
| SNPS | +8.94% | 419.81 → 457.33 | 12-08 after close 16:05 ET | FQ4 beat, FY27 guide | 60 |
| NTRS | −6.49% | 169.27 → 158.29 | 12-09 conference 08:00 ET | Q4 revenue-growth outlook cut | 60 |
| CNR | +10.01% | 70.70 → 77.78 | 12-09 morning (~08:20 ET, approx.) | UBS upgrade to Buy | 45 |
| ORA | −9.67% | 90.61 → 81.85 | 12-08 after close 16:40 ET | ~$600M offering at $84.30 | 45 |
| RIVN | −8.70% | 11.84 → 10.81 | 12-09 intraday 13:15 ET | Autonomy & AI Day | 45 |
| NU | +8.49% | 12.01 → 13.03 | 12-08 after close 17:41 ET | $2.0B buyback, Investor Day | 45 |
| ATEN | −6.49% | 40.22 → 37.61 | 12-09 pre-open 06:38 ET | $100M direct offering | 45 |
| PRGO | −5.89% | 16.64 → 15.66 | 12-09 pre-open 08:30 ET | New CEO | 45 |
| CMG | +6.95% | 38.15 → 40.80 | 12-09, by the open | Bernstein note, JPM PT raise | 30 |

Prior ≥5% sessions inside the window:
- MBX: 4 (11-25, 12-02, 12-03, 12-08).
- DNTH: 2 (11-24, 12-02).
- AVAV: 1 (12-08).
- ORA: 1 (12-03).
- ATEN: 1 (12-08).

**Rejected or excluded.**
- **MOD +22.70% (204.57 → 251.00): deal-pinned.** Samsung's $267.35 all-cash definitive agreement leaves a 6.51% spread. The 12-08 row passed MOD on the earlier 12-04 anchor; see Watchlist below.
- **SMCI +6.85%:** its DOJ-statement event does not explain an up move (low significance).
- **Continuations:** WLY, SAIL, BRC (12-08 pre-open prints), FRO (mechanical $2.38 ex-dividend) and MAAS. SAIL and WLY chain to the 12-08 row on the same anchor, so the 12-08 disposition stands.
- **Held:** RVMD +5.24%, a held B name with no own catalyst.
- **Theme-only, 91 names:** crypto (MARA, CIFR, RIOT, HUT, COIN, MSTR, GLXY, IREN, WULF), memory and AI hardware (MU, CBRS, FN, CLS, WDC, ARM, MRVL, ALAB), software and cyber (FROG, RBRK, NET, OKTA, GTLB, NTSK, ZM, DOCU), gold miners, airlines and others.
- **Dropped on IBKR:** 18 names fell below 5%.
- **Agreement:** both 15, ai_only 0, rule_only 110.

### 4. Sector-level moves (research-screen `32912187-56c8-4264-9338-076eb3967019`)

All 11 SPDR sector ETFs were measured on IBKR bars from the registry ids. The XLC 12-08 close of 111.77 matches the 12-08 row.
- **XLB +1.27%** (51.13 → 51.78; conviction 45): gold +1.5%, a critical-minerals bid (MP, USAR, ALM) and the miners.
- **XLI +1.09%** (166.77 → 168.58; 45): defense and aerospace sympathy with AVAV (KTOS, KRMN, FTAI, TDG), airlines (UAL, AAL, SKYW) and AI power names (STRL, MTZ, POWL).
- **XLK +0.83%** (159.55 → 160.87; 60, a dispersion write-up): memory and AI hardware up, software and cyber down.
- **The rest:** XLF −0.30, XLV −0.70, XLY −0.41, XLP −0.64, XLE +0.26, XLU 0.00, XLRE +0.30, XLC −0.38.

No sector moved 2% or more.

### 5. Notable commentary

- **Micron.** One broker cut its PT to $1,000 from $1,500 and kept Outperform; sources name either RBC or Stifel. It sees FY27 DRAM contract prices +10–15% q/q and HBM +80–100%. Bernstein had downgraded the stock earlier (server DDR5 spot −20.6% m/m in November).
- **JPMorgan:** the big five hyperscalers will spend $2.4T in capex across 2027–28 (+44% in 2027).
- **Apollo's Slok:** "The Fed Is Fighting the Wrong Battle". Banks were split on a January hike before the meeting.
- **Oil.** Goldman's December Brent forecast is $105, with a $140 2027 scenario. ANZ sees Brent above $100. Chevron's Wirth says Gulf attacks are "not sustainable".

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical exit-trigger sweep.** All 27 tranches (15 B, 12 D) were checked against the union of `state.current_positions` and live `get_account_positions`. Shares match on every ticker. No position is in IBKR without a book row, so there is no reconciliation lag. IBKR closes are dated 12-09.
- **Convergence targets:** none hit. The nearest are ARQT 31.31 vs 32.00, IRTC 107.61 vs 111.00 and RVMD 185.34 vs 188.00.
- **Time exits:** none due. The earliest is 2027-01-15.

**Kill-trigger sweep.** `perf.kill_flags` (as of 2026-12-09) has every flag FALSE: drawdown, runaway, m2m, evidence and interim warning.
- B: current_drawdown −0.31%, excess vs SGOV +21.2%.
- D: −9.57% from peak, excess −2.2%.
- **B pairwise correlation:** `analytics.b_pairwise_correlation` returns NULL avg / overlap (n=15, no qualifying ≥40-day pairs), so it does not fire.

**Thesis-invalidation check, per position.**
- **NRIX (B) — YES, invalidation_1.** The criterion reads "…or Sanofi terminates additional Nurix-licensed programs."
  - On 12-08 after the close, Nurix announced that Sanofi gave written notice terminating the STAT6 collaboration target. Global rights, including the clinical-stage NX-3911, revert within 90 days (Nurix IR release).
  - The market read it as a positive reversion (+14.0% to 16.26). The release gives no link to the earlier nonclinical findings.
  - The criterion was frozen at entry and is met as written. **EXIT TRIGGERED.** At about +5.8% over cost, the exit realizes a gain.
- **ANDE (B) — fundamental criteria NO; the invalidation_5 review trigger stays in force.** It closed 42.94, under the raw $52 level (no dividend drift recorded). The close has been under $52 since 12-01, on ordinary volume. This is a standing review trigger, not a new exit.
- **MCY (B) — NO.** It closed 79.07, above the $79 trigger but below the 81.78 low. The pre-window closes under $79 were on ordinary volume.
- **SM (B) — NO.** The 12-07 $2B South Texas sale pays down debt and lifts the buyback to $1B. It is not dilutive. Watch the 2027 guide against the 435 MBoe/d base in invalidation_2.
- **ROK, EXPE, UBER, GEV, GOOGL (before the window).** These had downgrades or initiations dated before the window. None matches a criterion.
- **All other B names — NO.** ALB, ARQT (positive data), AZO, CYTK, DDOG, ECG, IRTC, MTRN and RVMD show no new criterion-relevant development.
- **D book — NO.** No print fell in the window; every D criterion is quarterly or structural. The EU named AWS a DMA cloud gatekeeper (12-09) and Amazon will appeal; no AMZN criterion covers it.
- **Dividend netting:** no price-level criterion is near a breach. EXPE, MTRN and ROK convergence levels drift by under 0.4% after netting.

**Watchlist candidacy.** MOD's 12-08 B handoff (anchor 12-04) is overtaken by the 12-08 definitive all-cash deal and is now deal-pinned. No other watchlist names changed.

## ANALYSIS — OPPORTUNITY CHECK

**B is ACTIVE.** Each of the 15 Layer-2 passes is an own-event ≥5% reaction that meets B's frozen entry criterion 1 on its reaction session, with no deal pin. Each needs full thesis construction in a separate session.
- No duplicate four-part identity exists in queue or decision history. Earlier keys for AVAV, CHWY, CNR and RIVN carry different, older anchors.
- Prior qualifying sessions are listed above. MBX's four other ≥5% sessions in the window make its 12-09 reaction the least clean.

A, D and E are gated, so nothing was evaluated for them.

**C (FOMC-only carve-out).** The FOMC resolved on 12-09, and the next meeting is 2027-01-26/27, outside a 45-day catalyst window from today. No C candidate.

## ANALYSIS — ADD-CANDIDATE CHECK

27 A/B/D tranches were evaluated and **0 were flagged** (decision log `e3d0fe5c-229f-43e5-925c-40a09bf614ad`).
- **NRIX — declined at the hard gate.** invalidation_1 is met, so it routes to RISK as an exit.
- **ARQT — not re-flagged.** It was flagged on 12-08, and nothing in this window is new.
- **ANDE and MCY — no add.** Both sit at their price-level review triggers.
- **SM — no add before the February guide.** The asset sale lowers its production base.
- **D dips — no add.** GEV, GOOGL, TSM and UBER (−13% to −24% vs cost) predate the window and D reads DO-NOT-ACTIVATE.
- **`invalidation_criteria_evaluable` is TRUE for all 27.** None is NULL, none carries the NOT_DISCRETELY_RECORDED marker, and none carries NOT_ASSESSED_BY_THIS_BACKFILL.

## ANALYSIS — REGIME CHECK

**No router review recommended.**
- **Measured triggers (left to D2 / D2a).** The FOMC hike confirms the standing hawkish `policy_stance`, so the axis is unchanged. VIX stays NORMAL (20.73), SPY_TREND is NEUTRAL, and breadth is 56.88 (HEALTHY, −0.40).
- **Geopolitical producer: no qualifying shock event.** The 12-07/12-08 Hormuz mine and tanker strikes, the Umm Slal LNG carrier hit and the Houthi Saudi strikes continue a campaign inside the Gulf structure that has been open since 2026-09-09. `shock_overlay` is `latent`. Brent's two-session window (P 12-07 89.53, S1 12-08 90.84, S2 12-09 90.01) shows +0.48 over the window, nowhere near an elevation, so nothing qualifies even as PENDING.
- **No qualifying resolution event.** No ceasefire, settlement, blockade lift or sanctions settlement is in force. The Senate funding-cutoff talks are not enacted, and Bessent says the campaign will intensify.

## EQUITY-BREADTH OBSERVATION

- **Value of record:** **56.88** for session 2026-12-09, from Barchart `$S5TH` ("Quote Overview for Wed, Dec 9th, 2026", stamped 21:50 ET, after the close, so settled).
  - Previous Close 57.28 equals the stored 12-08 value.
  - It is not a vendor carry and not an exact repeat.
  - The page's Open/High/Low block (59.08/59.08/54.89) is identical to the 12-08 page, so those fields look stale. The close and change fields are consistent.
- **Sources:** ONE usable settled source. ChartRow is dated the same session: 283 of 496 eligible = 57.06%. With no ChartRow 12-08 count on record, the check spans 12-07 → 12-09: ChartRow −1.00 vs `$S5TH` −1.20, `chartrow_dod_gap=0.20`.
- **Write:** one row to `events.regime_events` (`TECHNICAL_INPUT`/`EQUITY_BREADTH_PCT`, as_of 2026-12-09). It is a Wednesday run, so no MacroMicro re-probe.
- **Note for D2a:** D2a's 12-09 STEP 1e carried 57.28 forward because D1 had halted. This row lands after that.

## RECOMMENDED ACTIONS

- **Exit (B) NRIX** — invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release, 12-08 after the close). The criterion includes "Sanofi terminates additional Nurix-licensed programs".
- **New entry (B) MBX** — Phase 1 obesity data, anchor 2026-12-09, +64.07%. Full thesis construction required in a separate session.
- **New entry (B) AVAV** — FQ2 beat and raised guide, anchor 2026-12-08 (after close), +33.84%. Full thesis construction required.
- **New entry (B) CHWY** — FQ3 beat and raised guide, anchor 2026-12-09, +28.25%. Full thesis construction required.
- **New entry (B) DNTH** — Phase 2 MMN data, anchor 2026-12-09, +20.96%. Full thesis construction required.
- **New entry (B) NAVN** — FQ3 beat and raised guide, anchor 2026-12-08 (after close), +17.70%. Full thesis construction required.
- **New entry (B) VAC** — guidance raised plus 2027 targets, anchor 2026-12-09, +10.50%. Full thesis construction required.
- **New entry (B) SNPS** — FQ4 beat and FY27 guide, anchor 2026-12-08 (after close), +8.94%. Full thesis construction required.
- **New entry (B) NTRS** — Q4 revenue-growth outlook cut, anchor 2026-12-09, −6.49%. Full thesis construction required.
- **New entry (B) CNR** — UBS upgrade, anchor 2026-12-09, +10.01%. Full thesis construction required.
- **New entry (B) ORA** — ~$600M offering, anchor 2026-12-08 (after close), −9.67%. Full thesis construction required.
- **New entry (B) RIVN** — Autonomy & AI Day, anchor 2026-12-09, −8.70%. Full thesis construction required.
- **New entry (B) NU** — $2.0B buyback and Investor Day targets, anchor 2026-12-08 (after close), +8.49%. Full thesis construction required.
- **New entry (B) ATEN** — $100M direct offering, anchor 2026-12-09, −6.49%. Full thesis construction required.
- **New entry (B) PRGO** — new CEO, anchor 2026-12-09, −5.89%. Full thesis construction required.
- **New entry (B) CMG** — Bernstein note and JPM PT raise, anchor 2026-12-09, +6.95%. Full thesis construction required.
- **Watchlist: demote MOD (B)** — the 12-08 handoff (anchor 2026-12-04) is now pinned by Samsung's $267.35 all-cash definitive agreement (12-08). Do not build a B thesis on it.

```yaml d1_actions
- action: exit
  ticker: NRIX
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "B:NRIX:2026-11-15 invalidation_1 met: Sanofi terminated the STAT6 collaboration target (Nurix release 2026-12-08 after close); criterion text includes 'Sanofi terminates additional Nurix-licensed programs'"
- action: thesis
  ticker: MBX
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "Ph1 MBX 4291 once-monthly GLP-1/GIP data 07:00 ET; +64.07% (48.99 -> 80.38); 4 prior >=5% sessions in window; $400M offering after close"
- action: thesis
  ticker: AVAV
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "FQ2 FY27 beat and FY27 guide raise, released 12-08 16:10 ET; reaction 12-09 +33.84% (104.64 -> 140.05)"
- action: thesis
  ticker: CHWY
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "FQ3 FY26 beat, FY guide raised, +$1.25B buyback, 07:05 ET; +28.25% (20.57 -> 26.38)"
- action: thesis
  ticker: DNTH
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "Positive Ph2 MoMeNtum claseprubart MMN data 07:00 ET; +20.96% (81.09 -> 98.09); $300M offering after close"
- action: thesis
  ticker: NAVN
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "FQ3 FY27 beat, first GAAP op profit, FY27 guide raised, 12-08 16:05 ET; reaction 12-09 +17.70% (28.75 -> 33.84)"
- action: thesis
  ticker: VAC
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "FY26 guide raised, 2027 guide and 2029 targets above consensus, 07:30 ET; +10.50% (109.19 -> 120.66)"
- action: thesis
  ticker: SNPS
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "FQ4 FY26 beat, ~$14B backlog, FY27 guide above consensus, 12-08 16:05 ET; reaction 12-09 +8.94% (419.81 -> 457.33)"
- action: thesis
  ticker: NTRS
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "CFO cut Q4 revenue-growth outlook to 5-6% at the Goldman conference 08:00 ET; -6.49% (169.27 -> 158.29)"
- action: thesis
  ticker: CNR
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "UBS upgrade to Buy, PT $102, 12-09 morning (time approximate); +10.01% (70.70 -> 77.78)"
- action: thesis
  ticker: ORA
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "Upsized ~$600M common offering priced at $84.30, launched 12-08 16:40 ET; reaction 12-09 -9.67% (90.61 -> 81.85)"
- action: thesis
  ticker: RIVN
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "Autonomy & AI Day 13:15 ET (intraday); -8.70% (11.84 -> 10.81)"
- action: thesis
  ticker: NU
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "$2.0B buyback and Investor Day 2031 targets, 12-08 17:41 ET; reaction 12-09 +8.49% (12.01 -> 13.03)"
- action: thesis
  ticker: ATEN
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "$100M registered direct offering at $35.00, 06:38 ET, second raise in a week; -6.49% (40.22 -> 37.61)"
- action: thesis
  ticker: PRGO
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "Albert A. Manzone named President and CEO, 08:30 ET; -5.89% (16.64 -> 15.66)"
- action: thesis
  ticker: CMG
  strategy: B
  qualifying_event_date: 2026-12-09
  source_research_screen_id: 6f1bc18e-0877-4355-a653-2149fddc28ae
  detail: "Bernstein post-visit traffic note and JPMorgan PT raise to $42, by the open; +6.95% (38.15 -> 40.80); conviction 30"
- action: watchlist
  ticker: MOD
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "Demote the 12-08 MOD B handoff (anchor 2026-12-04): Samsung signed a definitive all-cash deal at $267.35 (12-08 17:56 ET), so MOD is deal-pinned"
```
