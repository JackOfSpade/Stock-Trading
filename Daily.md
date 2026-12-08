2026-12-08
<!-- d1_scan_through_utc: 2026-12-08T22:30:00Z -->

# Daily Market Development Scan — session 2026-12-08 (Tue)

Scan window: 2026-12-07 15:32 MT → 2026-12-08 15:30 MT. The start is the prior `Daily.md` marker `2026-12-07T22:32:57Z`; git agrees (last Daily.md commit 2026-12-07T22:33:06Z). One session (Tue 12-08) is in the window; no gap.

SCAN MODE: **FULL for B**, which reads `ACTIVATE` (M4 2026-12-08 flip, read live from `state.current_regime`). This is the first FULL-mode screen after the router-gated stretch, so the FIRST-FULL-RUN RE-CHECK OF GATED NAMES ran. A (DO-NOT-ACTIVATE), D (DO-NOT-ACTIVATE) and E (DO-NOT-ACTIVATE — PENDING div-E-202612-1) are GATED, and nothing was evaluated for them. C is `HYBRID ACTIVATE (FOMC-only)`, so only its carve-out class is evaluated.

- **Indices (IBKR closes).** SPY 721.14 → **724.36 (+0.45%)**; SPX 7,222.54 → **7,256.78 (+0.47%; delayed index bar)**. Nasdaq Composite +0.84%, Dow +0.63%, Russell 2000 −0.32% (Reuters). This ends a two-day slide.
- **Volatility.** VIX 23.26 → **21.83** (IBKR CBOE bar, delayed). Inside NORMAL.
- **What drove it.** A software and cybersecurity rebound after SailPoint's pre-open beat: FTNT, CRWD, ZS, OKTA, RBRK and QLYS all rose, IGV was about +3.5% and MSFT +4%. Cable and media also rose on Wolfe's Comcast upgrade (CMCSA +8.5%, CHTR +11.5%). Semis lagged: NVDA fell for a fifth session (−0.8%; about −16% over four sessions), and SOX was −0.7%.
- **Rates, FX, gold, crypto.** The 10-year was about 5.00% (Yahoo ^TNX; precise close single-sourced). DXY close not found. Gold was about $3,783 (flat). Bitcoin was about $47.3k (−0.5%).
- **Oil.** Brent (BZUSD, provisional same-evening read) **90.72 on 2026-12-08**, against 89.89 on 2026-12-07 in the same FMP series (+0.83; the 12-07 value was restated from the 89.53 stored last night). Reuters: "oil prices rise as Hormuz shipping risk outweighs surplus concern."
- **Breadth.** **57.28** for 12-08 (Barchart `$S5TH`, stamped 16:44 ET, settled), down from 58.08. See EQUITY-BREADTH OBSERVATION.

## TL;DR

- **Exits triggered: none.** No convergence target or time exit was hit on 12-08 closes. The two exits staged earlier, SYY and RELY (B), now show 0 shares in IBKR, so they have filled; D2a reconciles them. Kill flags are all FALSE.
- **New entry candidates: 21 (Strategy B thesis handoffs).** 16 are 12-08 own-event movers: COGT, UNFI, WLY, CYTK, MANU, SAIL, APP, OC, CMCSA, THO, AZO, WFRD, LYFT, SEZL, ALB and TOL. 5 come from the gated re-check: FRHC, IEP, MOD, VERA and RBLX.
- **Add candidates: 1 — ARQT (B), strengthened conviction.** Positive vitiligo Phase 2 PoC came after the 12-08 close; criteria are unbreached. 0 of the other 25 tranches flagged.
- **Watchlist changes: none.** Now that B is not gated, passes route as thesis handoffs, not index entries.
- **Regime review: no D1 flag.** There are new Hormuz tanker incidents (12-07), but Brent's two-session window does not rise, and nothing is resolved.

Park: VOO-only pin verified

Paper book (J): 115 calls, 548/30 realized, net_mu -0.53%, ready=FALSE

## DEVELOPMENTS

### 1. Market-wide breaking events

- **Iran / Hormuz / Gulf (channel: US blockade of Iranian ports plus Iran's restriction of Hormuz).** No ceasefire, settlement, blockade lift, sanctions change or formal reopening is in force.
  - On 12-07, the IRGC said 3-4 tankers hit mines in Hormuz, and UKMTO reported an LNG tanker hit by a projectile northeast of Khasab. Marisks counts six tankers attacked off the UAE in about 48 hours. Attackers are unidentified.
  - Iran said on 12-06 that it had sent a new ceasefire draft via Pakistan and Qatar. There is no US response (JINSA, citing TASS). Talks are stalled ("ball is in Washington's court," Araghchi).
  - No new incident dated 12-08 was found. ANZ flagged strikes near Fujairah as the larger risk.
- **Nvidia.** The 10-Q extension deadline under the 12-04 NT 10-Q is about 12-09. The probe covers the CEO's relationship with a Megaspeed executive, a former EVP and a Super Micro sales lead. ICFR material weaknesses are disclosed, and the FY2026 ICFR opinion "should no longer be relied upon" (CFO Dive 12-07). No new filing on 12-08; NVDA −0.8%.
- **AI-capex tone (no hyperscaler pull-back).**
  - Bloomberg Intelligence cut its 2027-30 neocloud capex estimate by about 40%. JPMorgan says 3 of the top 10 AI spenders are signalling a peak within two years (unnamed).
  - SoftBank CDS is at its widest since 2009.
  - Hyperscaler 2027 capex forecasts are still rising: Stifel $1.1T, Goldman $1.2T.
- **US funding deadline 12-11.** A continuing resolution into March is the likely vehicle. Shutdown odds are about 22% (Polymarket/Kalshi).

No material bankruptcies, disasters or unscheduled regulatory actions found beyond the above.

### 2. Scheduled events that resolved in the window

- **Earnings (Nasdaq key-less calendar, ≥$2B).** Each is verified against the issuer's own release or EDGAR 8-K (Item 2.02) timestamp.
  - **TOL** (after the close 12-07, 8-K 21:39Z, FQ4): EPS $4.11 vs about $4.88 consensus (miss). Revenue about $3.63B (beat). Net signed contracts $2.11B and backlog $4.81B, both short. FY27 adjusted gross-margin guide 25.0%. **−5.48%** on 12-08 (IBKR).
  - **AZO** (8-K 11:55Z, FQ1): EPS $37.51 vs about $36.06 (beat); domestic comps +3.5%. **−6.74%**.
  - **SAIL** (8-K 12:10Z, FQ3): adjusted EPS $0.08 in line or a beat; ARR $1.30B (+25%); FY27 revenue guide $1.268-1.272B. **+11.12%**.
  - **UNFI** (8-K 12:02Z): **+13.85%**. **WLY** (8-K 14:23Z, FQ2): **+13.33%**. **THO** (8-K 11:32Z, FQ1): **−7.17%**.
  - **ASO**: EPS $1.29 vs $1.32 (miss), $1B buyback, guide raised; −2.97%. **KFY**: beat; +1.29%. **OLLI**: $0.80 vs about $0.77; +0.37%. **CNM**: +3.57%.
  - **After the close 12-08 (these react 12-09, not this session):**
    - SNPS: revenue $2.612B vs $2.56B, non-GAAP EPS $4.42 vs $4.12, FY27 revenue guide $11.1-11.2B; about +4.8% after hours.
    - LULU: Q3 revenue $2.34B (−9%); about −5.9% after hours.
    - AVAV: revenue $549.5M vs $510M, adjusted EPS $0.89 vs about $0.44, FY27 guide raised; about +5% after hours.
    - NAVN: revenue $273.5M vs about $256M; about +11.6% after hours.
    - GME: net sales $746.0M vs $771.6M; about −4% after hours.
    - Also out: BRZE (revenue $236.7M) and BR (8-K 21:16Z). CASY was not yet out.
- **Macro.** NFIB small-business optimism for November was 95.2 vs about 98.0 expected, the lowest since October 2024 (NFIB release).
- **Fed.** FOMC decision Wed 12-09, 2:00 pm ET, with an SEP and Chair Warsh's press conference. A 25bp hike to 4.00-4.25% is about 95% priced (CME FedWatch). November CPI is due Thu 12-10.
- **FDA.** Cogent: the FDA told the company a REMS is required for bezuclastinib (liver-injury risk), so the 12-30 PDUFA date is expected to slip (company release, after the close 12-07). No FDA approval or CRL dated 12-07..12-08 was found for another sponsor ≥$2B. FDA CBER's list shows only 12-04 Merck vaccine letters, before the window.

### 3. Large single-name moves (FULL-mode screen, research-screen `664c2839-3325-49ec-a87f-c839cd7659e9`)

**Discovery.** 2,076 of 2,082 US names ≥$2B were measured from the key-less Nasdaq chart endpoint (4:00 PM ET point over previousClose). The chart's previousClose was stale (the 12-04 close) for 159 symbols. Those were re-based on the dated 12-07 close from the Nasdaq historical endpoint before thresholding, which surfaced BKD, FROG, OKTA and CRWD, and dropped false two-session moves such as NVDA −6.5%, which was really −0.8%.
- **Population.** 520 names moved ≥2%. EDGAR submissions were read for all of them (one paced re-fetch after the SEC rate threshold).
- **IBKR confirmation.** 147 names were confirmed on IBKR daily bars, in sequential batches of at most 30.
- **Not measured.** CCZ, CIG.C, ENJ and GJS had no dated Nasdaq print. BRK A and BRK B had no Nasdaq data, so they were measured on IBKR (+0.14% / +0.19%).

**Passed, B floor (21) — Strategy B thesis handoffs:**

| Ticker | Move (IBKR) | Closes | Anchor | Reaction | Event | Conv. | Prior >=5% |
|---|---|---|---|---|---|---|---|
| COGT | -31.89% | 38.47 -> 26.2 | 2026-12-07 | 2026-12-08 | regulatory: 2026-12-07 after the close (company GlobeNewswire release) | 75 | 3 |
| UNFI | +13.85% | 48.65 -> 55.39 | 2026-12-08 | 2026-12-08 | earnings: 8-K Items 2.02/9.01 accepted 2026-12-08T12:02Z (pre-open) | 60 | 1 |
| WLY | +13.33% | 47.05 -> 53.32 | 2026-12-08 | 2026-12-08 | earnings: 8-K Items 2.02/7.01/9.01 accepted 2026-12-08T14:23Z (pre-open) | 60 | 0 |
| CYTK | -13.27% | 60.23 -> 52.24 | 2026-12-08 | 2026-12-08 | material-agreement: 8-K Items 1.01/9.01 accepted 2026-12-08T11:06Z (pre-open) | 45 | 1 |
| MANU | +13.90% | 21.3 -> 24.26 | 2026-12-08 | 2026-12-08 | M&A-report: Telegraph report during the 2026-12-08 session (intraday; secondary timing) | 45 | 1 |
| SAIL | +11.12% | 23.57 -> 26.19 | 2026-12-08 | 2026-12-08 | earnings: 8-K Items 2.02/9.01 accepted 2026-12-08T12:10Z (pre-open) | 60 | 2 |
| APP | +11.40% | 389.04 -> 433.38 | 2026-12-08 | 2026-12-08 | analyst-rating: Stifel initiation published pre-open 2026-12-08 | 45 | 2 |
| OC | +9.52% | 119.81 -> 131.22 | 2026-12-08 | 2026-12-08 | activist: Ancora stake disclosure during the 2026-12-08 session (intraday) | 60 | 1 |
| CMCSA | +8.55% | 25.16 -> 27.31 | 2026-12-08 | 2026-12-08 | analyst-rating: Wolfe Research upgrade published pre-open 2026-12-08 | 45 | 0 |
| THO | -7.17% | 73.34 -> 68.08 | 2026-12-08 | 2026-12-08 | earnings: 8-K Items 2.02/7.01/9.01 accepted 2026-12-08T11:32Z (pre-open) | 60 | 0 |
| AZO | -6.74% | 3237.06 -> 3018.95 | 2026-12-08 | 2026-12-08 | earnings: 8-K Items 2.02/9.01 accepted 2026-12-08T11:55Z (pre-open) | 60 | 0 |
| WFRD | +6.98% | 76.84 -> 82.2 | 2026-12-08 | 2026-12-08 | M&A-acquirer: 8-K Item 7.01 accepted 2026-12-08T13:19Z (pre-open) | 45 | 0 |
| LYFT | -6.89% | 16.55 -> 15.41 | 2026-12-08 | 2026-12-08 | analyst-rating: MoffettNathanson downgrade published pre-open 2026-12-08 | 45 | 2 |
| SEZL | -6.25% | 159.27 -> 149.31 | 2026-12-07 | 2026-12-08 | insider-sale-plan: SC 13D/A accepted 2026-12-07T23:10Z (after the close) | 45 | 1 |
| ALB | -5.58% | 84.42 -> 79.71 | 2026-12-07 | 2026-12-08 | restructuring: 8-K Items 2.05/2.06/7.01 accepted 2026-12-07T22:15Z (after the close) | 60 | 0 |
| TOL | -5.48% | 144.64 -> 136.71 | 2026-12-07 | 2026-12-08 | earnings: 8-K Items 2.02/9.01 accepted 2026-12-07T21:39Z (after the close) | 60 | 0 |
| FRHC | -25.40% | 175.62 -> 131.01 | 2026-12-04 | 2026-12-04 | enforcement: SEC release during the 2026-12-04 session (intraday) | 75 | 1 |
| IEP | -18.53% | 2.86 -> 2.33 | 2026-12-04 | 2026-12-04 | credit-event: Bloomberg report during the 2026-12-04 session (intraday) | 60 | 5 |
| MOD | +32.59% | 142.59 -> 189.06 | 2026-12-04 | 2026-12-07 | M&A-report: Bloomberg report after the 2026-12-04 close | 60 | 1 |
| VERA | -8.82% | 35.04 -> 31.95 | 2026-12-07 | 2026-12-07 | analyst-rating: BofA downgrade published pre-open 2026-12-07 | 45 | 3 |
| RBLX | +7.97% | 59.74 -> 64.5 | 2026-12-07 | 2026-12-07 | analyst-rating: BofA upgrade published pre-open 2026-12-07 | 45 | 1 |

The last five rows come from the **first-full-run re-check of gated names**. The pool held 72 names; the top 25 by size were checked.
- **Passed:** FRHC, IEP, MOD, VERA and RBLX, each with a dated anchor inside an open 10-session window.
- **Window closed:** AMBA, NVDA, PDD, GPN and AMD.
- **Anchor still unresolved:** AKAM, ATRC, FTNT, MEOH and USAR.
- **No own event:** CBRS, BLSH, COIN, ETON, NLST, ABCL, BAH and AMC. PBLS's only cause is a secondary-source lock-up claim.
- **CSCO data error.** CSCO's 12-07 router-gated tuple (−14.84%, close 93.22) was a discovery-close error. IBKR has CSCO **+1.08%** that session (109.46 → 110.64).

**Sub-floor context (below 5%, never B candidates):**
RVMD -4.64% (management-change), AGCO -4.37% (cybersecurity-incident), LTH -4.39% (equity-offering), AVTR -4.21% (investor-update), SUNB +3.93% (earnings), CPRT +3.74% (shareholder-vote), CNM +3.57% (earnings), COHR -3.54% (management-change), ASO -2.97% (earnings), ON -2.69% (corporate-event), SWK -2.54% (investor-update), PODD +2.40% (management-change), IT +2.22% (management-change)

**Rejected (69, in `rejected_notable` by code):** NO_OWN_EVENT 52, OWN_EVENT_PRIOR_SESSION 7, NON_COMMON_LISTING 3, OWN_EVENT_LOW_SIGNIFICANCE 3, ANCHOR_UNRESOLVED 1, HELD_POSITION 1 (DDOG), OWN_FILING_SUBSTANCE_UNESTABLISHED 1 (AAON) and OWN_EVENT_AFTER_CLOSE 1 (BR).
- **Largest no-event movers:** MBX −15.6% (12-09 obesity readout pending), LUMN +13.3%, SSMR −10.4% and SMMT −10.4%, plus the software and cyber group (FTNT, EXTR, FSLY, RBRK, QLYS, GTLB, ESTC, TENB, ZM, OKTA, FROG) on the SailPoint read-through.
- **Same-anchor continuations:** FRHC +20.7%, MOD +8.2% and RBLX +6.1% on 12-08 chain forward from the re-check passes and carry no second item.
- **No own 12-08 event:** CHTR +11.5% moved in sympathy with Comcast's upgrade.
- **Near the rail, dropped below 5% on IBKR:** NFEGP, FNF, DIOD, ENPH, SNPS, TWST, KVYO, ZS, DYN, RCUS, USAR, NG, STOK and CRWD. Discovery disagreed with IBKR on several, and IBKR rules.

### 4. Sector-level moves (research-screen `a12fd6f1-3a9d-4bbe-8b18-c792dba6e156`)

| ETF | 12-07 | 12-08 | Move | Conviction | Driver |
|---|---|---|---|---|---|
| XLC | 109.91 | 111.77 | +1.69% | 60 | Cable and media bid: Wolfe CMCSA upgrade, CHTR +11.5%, Stifel META initiation |
| XLK | 157.23 | 159.55 | +1.48% | 60 | Software and cyber rally after SailPoint; MSFT +4% offset a fifth NVDA decline |
| XLB | 51.72 | 51.13 | −1.14% | 30 | Materials lagged (ALB −5.6% on Kemerton); no single driver |

The other eight moved under 1%: XLF +0.21%, XLV −0.13%, XLY −0.12%, XLP −0.51%, XLE +0.27%, XLI −0.08%, XLU −1.00% (−0.996%, under the rail), XLRE −0.27%. Every 12-07 close matched the prior row (registry check passed).

### 5. Notable commentary

- **Rating changes on 12-08.**
  - Upgrades: Wolfe upgraded CMCSA, PH and IR to Outperform; Truist upgraded KEYS to Buy; Morgan Stanley upgraded ZBIO and ELAN; JPMorgan upgraded RKT; William Blair upgraded ULTA.
  - Downgrades: Wolfe downgraded ETN, EMR and VLTO to Peer Perform; BNP downgraded TSLA to Underperform; MoffettNathanson downgraded **UBER** to Neutral and LYFT to Sell; Morgan Stanley downgraded ZTS; Jefferies downgraded CSX and CP to Hold.
- **Initiations.** Stifel initiated Buy on AMZN, META, SPOT, APP and U. Loop Capital initiated **RELY** at Buy ($31). Guggenheim initiated **EXPE** at Neutral ($265).
- **Strategist.** Morgan Stanley's Wilson calls the FOMC a "bullish resolution" (Bloomberg 12-07). No Fed speeches (blackout).
- **Short report.** Culper Research published on AppLovin midday 12-08; APP still closed +11.4%.

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical sweep (union of `state.current_positions` and IBKR `get_account_positions`).**
- **Reconciliation.** BigQuery holds 26 tranches. The connector shows SYY and RELY at **0 shares**: their staged convergence exits (instructions 100 and 101) have filled, and BigQuery still reads EXIT_PENDING until D2a's Step-0 reconciliation. Every other connector position matches BigQuery (multi-tranche AMZN, DIS, GOOGL and TSM sum exactly). VOO is the park. There is no reconciliation-lag position.
- **Targets.** No open B tranche closed at or through its convergence target on 12-08 (IBKR closes):
  - DDOG 188.88 / 202
  - IRTC 105.65 / 111
  - RVMD 176.11 / 188
  - ARQT 30.22 / 32
  - MCY 78.10 / 96
  - the rest are further away.
- **Time exits.** None is due: every B tranche runs to 2027-01-15, and D has no maximum hold.

**Kill-trigger sweep.** `perf.kill_flags` as of 12-07 shows every flag FALSE for B and D (drawdown, runaway, m2m, evidence, interim warning). Re-marked on 12-08 IBKR closes:
- **B:** book −0.38% on the day, unit about 1.195 against a peak of 1.232, drawdown about −3.0%. TWR about +19.5%, not doubled.
- **D:** book +0.19%, unit about 1.004 against a peak of 1.106, drawdown about −9.3%.

No termination or runaway flag. There is no open interim-underperformance alert to heal. B pairwise correlation is NULL (no qualifying ≥40-day pairs), so there is no alert.

**Judgment-laden invalidation criteria.** Sources: the held-position news leg (Parallel) and EDGAR for all 22 issuers since 12-07. **No criterion is MET.**
- **SM (B).** The 12-07 8-K sells South Texas assets to BKV for $2.0B cash (about 46 MBoe/d), closing 1Q27, and lifts the buyback to $1B at close.
  - invalidation_3 is **NOT MET**: the sale deleverages.
  - invalidation_2 (production baseline) is **ambiguous** after close and needs re-baselining when SM revises its guide. It is not met today.
- **ARQT (B).** The 12-08 after-close 8-K reports positive vitiligo Phase 2 PoC for ZORYVE foam 0.3%. invalidation_1 **NOT MET** (a positive outcome). This is the add flag below.
- **NRIX (B).** −4.6%, and an 8-K 8.01 came after the 12-08 close (text unread). ASH poster 12-13. The law-firm "investigation" PR refers to the 11-03 Sanofi news, which is old. **NOT MET**.
- **RVMD (B).** The General Counsel departs by 2027-02-01. No criterion covers it. −4.6%. **NOT MET**.
- **ROK (B).** JPMorgan's 12-07 downgrade to Underweight (PT $378) is an analyst action; the FY27 guide is unchanged. The Form 4s are vest and withholding. Two 12-07 Form 144s are unread. The close of 394.23 is above the $360 invalidation_6 level. **NOT MET**.
- **DDOG (B).** +8.2% in the software rally. A secondary piece (12-06) recaps the 11-05 print. No new filing. **NOT MET**.
- **EXPE (B).** Guggenheim initiated at Neutral ($265). There is no new airspace closure, and the 12-07 tanker incidents are known context. The close of 251.76 is far below the dividend-adjusted 289.52 target. **NOT MET**.
- **MCY / ANDE (B).** Closes of 78.10 and 42.27 are still below their criterion-5 **review** lines ($79 / $52, engaged since 12-04). These are review triggers, not exits. A MCY director made an open-market buy (Form 4, 12-08). invalidation_1–4 **NOT MET**.
- **ECG, MTRN, IRTC (B) and the D capex legs (GEV, TSM, AMZN, GOOGL).** No hyperscaler or Nvidia 2027 capex or financing pull-back has been announced. Bloomberg Intelligence's neocloud cut and JPMorgan's unnamed "peak within two years" are adverse but secondary. **NOT MET**. GEV's orders-growth metric is next reported at the late-January print.
- **UBER (D).** MoffettNathanson downgraded it to Neutral; a rating is not a criterion. **NOT MET**. RTX (D): the 12-11 funding deadline is still open, and a CR would not cut procurement. **NOT MET**.
- **DIS, ISRG (D).** Nothing touches a criterion.

**Price-level criteria and dividends.** No price-level exit was tested against a raw close this run except convergence targets, and none was near. The MCY $79 review line is still mis-parsed as 81.78 by `bigquery/197`; the existing info alert remains open, and the line is engaged on either value.

**Watchlist candidates.** No existing watchlist name changed status on a development.

## ANALYSIS — OPPORTUNITY CHECK

- **B (ACTIVATE).** The 21 B-floor passes above are B candidates, each with a 10-trading-day window from its anchor. Thesis identities `(thesis-construction, B, ticker, qualifying_event_date)` were checked against open and terminal `events.queue_events` and recent screen rows. Earlier B items exist for APP (2026-07-19, 2026-11-04), SAIL (2026-06-22), RBLX (2026-10-29), OC (2026-11-04), MOD (2026-11-03), SEZL (2026-11-04) and CYTK (2026-11-04). All are different events, so none is a duplicate. None is deal-pinned: MOD and MANU are undefinitive talks or reports.
- **C (HYBRID, FOMC-only).** The 12-09 FOMC decision is the live carve-out catalyst and is already on C's calendar. No new carve-out candidate.
- **A, D, E.** Gated; not evaluated.

## ANALYSIS — ADD-CANDIDATE CHECK

1 of 26 A/B/D tranches flagged (decision-log `dff6fef8-b760-4985-b458-68b7f90512a3`).
- **ARQT (B), strengthened conviction.** New Phase 2 vitiligo data reinforces the thesis. Criteria are unbreached, and there is no A/C position in ARQT.
- **Declined at the hard gate:** ANDE and MCY (review lines engaged).
- **Exits filled:** SYY and RELY.
- **D tranches:** declined; D is DO-NOT-ACTIVATE.

Every tranche's `invalidation_status` is evaluable.

## ANALYSIS — REGIME CHECK

**No `router_review` flag.**
- **Escalation.** The 12-07 Hormuz incidents are dated: IRGC mine claims and the UKMTO projectile hit on an LNG tanker near Khasab. But they are unattributed, and the oil leg fails over the closed two-session window: P 12-04 91.63, S1 12-07 89.89, S2 12-08 90.72 (BZUSD, provisional), net −0.91. `shock_overlay` stands at `latent`.
- **Resolution.** Iran's ceasefire draft via Pakistan and Qatar (12-06) is a proposal; nothing is in force. No qualifying resolution event.
- **Measured triggers.** VIX 21.83 stays NORMAL. Breadth fell 0.80 points on the day; the month-over-month test is D2's.

## EQUITY-BREADTH OBSERVATION

**57.28** for session 2026-12-08 (Barchart `$S5TH`, "Quote Overview for Tue, Dec 8th, 2026", stamped 16:44 ET, so settled).
- **Bar checks.** Previous Close 58.08 equals the stored 12-07 row. Not a vendor carry; Low ≠ Close; not an exact repeat.
- **Sources.** ONE usable settled source. ChartRow's 200-day card states Dec 7 (288/496 = 58.06%), a one-session lag (`chartrow_unconfirmed=lag session 2026-12-07`).
- **Lagged check.** ChartRow 12-04 → 12-07 was −2.22, against the stored `$S5TH` −2.19: `chartrow_lagged_dod_gap=0.03 for 2026-12-07`, which confirms the prior row.
- **Write.** One row was written to `events.regime_events` (`TECHNICAL_INPUT`/`EQUITY_BREADTH_PCT`, as_of 2026-12-08). ChartRow is re-read as the run's last step.

## RECOMMENDED ACTIONS

- **THESIS — COGT (B).** Strategy B thesis candidate: COGT regulatory, 2026-12-07 after the close (company GlobeNewswire release); reaction session 2026-12-08, -31.89% (38.47 -> 26.2), conviction 75, 3 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — UNFI (B).** Strategy B thesis candidate: UNFI earnings, 8-K Items 2.02/9.01 accepted 2026-12-08T12:02Z (pre-open); reaction session 2026-12-08, +13.85% (48.65 -> 55.39), conviction 60, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — WLY (B).** Strategy B thesis candidate: WLY earnings, 8-K Items 2.02/7.01/9.01 accepted 2026-12-08T14:23Z (pre-open); reaction session 2026-12-08, +13.33% (47.05 -> 53.32), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — CYTK (B).** Strategy B thesis candidate: CYTK material-agreement, 8-K Items 1.01/9.01 accepted 2026-12-08T11:06Z (pre-open); reaction session 2026-12-08, -13.27% (60.23 -> 52.24), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — MANU (B).** Strategy B thesis candidate: MANU M&A-report, Telegraph report during the 2026-12-08 session (intraday; secondary timing); reaction session 2026-12-08, +13.90% (21.3 -> 24.26), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — SAIL (B).** Strategy B thesis candidate: SAIL earnings, 8-K Items 2.02/9.01 accepted 2026-12-08T12:10Z (pre-open); reaction session 2026-12-08, +11.12% (23.57 -> 26.19), conviction 60, 2 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — APP (B).** Strategy B thesis candidate: APP analyst-rating, Stifel initiation published pre-open 2026-12-08; reaction session 2026-12-08, +11.40% (389.04 -> 433.38), conviction 45, 2 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — OC (B).** Strategy B thesis candidate: OC activist, Ancora stake disclosure during the 2026-12-08 session (intraday); reaction session 2026-12-08, +9.52% (119.81 -> 131.22), conviction 60, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — CMCSA (B).** Strategy B thesis candidate: CMCSA analyst-rating, Wolfe Research upgrade published pre-open 2026-12-08; reaction session 2026-12-08, +8.55% (25.16 -> 27.31), conviction 45, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — THO (B).** Strategy B thesis candidate: THO earnings, 8-K Items 2.02/7.01/9.01 accepted 2026-12-08T11:32Z (pre-open); reaction session 2026-12-08, -7.17% (73.34 -> 68.08), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — AZO (B).** Strategy B thesis candidate: AZO earnings, 8-K Items 2.02/9.01 accepted 2026-12-08T11:55Z (pre-open); reaction session 2026-12-08, -6.74% (3237.06 -> 3018.95), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — WFRD (B).** Strategy B thesis candidate: WFRD M&A-acquirer, 8-K Item 7.01 accepted 2026-12-08T13:19Z (pre-open); reaction session 2026-12-08, +6.98% (76.84 -> 82.2), conviction 45, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — LYFT (B).** Strategy B thesis candidate: LYFT analyst-rating, MoffettNathanson downgrade published pre-open 2026-12-08; reaction session 2026-12-08, -6.89% (16.55 -> 15.41), conviction 45, 2 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — SEZL (B).** Strategy B thesis candidate: SEZL insider-sale-plan, SC 13D/A accepted 2026-12-07T23:10Z (after the close); reaction session 2026-12-08, -6.25% (159.27 -> 149.31), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — ALB (B).** Strategy B thesis candidate: ALB restructuring, 8-K Items 2.05/2.06/7.01 accepted 2026-12-07T22:15Z (after the close); reaction session 2026-12-08, -5.58% (84.42 -> 79.71), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — TOL (B).** Strategy B thesis candidate: TOL earnings, 8-K Items 2.02/9.01 accepted 2026-12-07T21:39Z (after the close); reaction session 2026-12-08, -5.48% (144.64 -> 136.71), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — FRHC (B).** Strategy B thesis candidate (gated re-check): FRHC enforcement, SEC release during the 2026-12-04 session (intraday); reaction session 2026-12-04, -25.40% (175.62 -> 131.01), conviction 75, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-04; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — IEP (B).** Strategy B thesis candidate (gated re-check): IEP credit-event, Bloomberg report during the 2026-12-04 session (intraday); reaction session 2026-12-04, -18.53% (2.86 -> 2.33), conviction 60, 5 prior >=5% session(s) in window; qualifying_event_date 2026-12-04; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — MOD (B).** Strategy B thesis candidate (gated re-check): MOD M&A-report, Bloomberg report after the 2026-12-04 close; reaction session 2026-12-07, +32.59% (142.59 -> 189.06), conviction 60, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-04; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — VERA (B).** Strategy B thesis candidate (gated re-check): VERA analyst-rating, BofA downgrade published pre-open 2026-12-07; reaction session 2026-12-07, -8.82% (35.04 -> 31.95), conviction 45, 3 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **THESIS — RBLX (B).** Strategy B thesis candidate (gated re-check): RBLX analyst-rating, BofA upgrade published pre-open 2026-12-07; reaction session 2026-12-07, +7.97% (59.74 -> 64.5), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md.
- **ADD — ARQT (B).** ADD candidate (Strategy B, strengthened conviction): ARQT positive Phase 2 PoC for ZORYVE foam 0.3% in vitiligo (8-K Item 8.01 accepted 2026-12-08T21:20Z, after the close), advancing to a registrational program; existing tranche B:ARQT:2026-11-15 (thesis ref 561f9ff6-a276-42e8-a506-9484be51f54c), close 30.22 vs tranche cost 28.20; at-entry invalidation criteria confirmed UNBREACHED. Full thesis construction required in a separate session, same rigor as a first entry, per Strategy.md 'Adding to an existing position'.

```yaml d1_actions
- action: thesis
  ticker: COGT
  strategy: B
  qualifying_event_date: 2026-12-07
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: COGT regulatory, 2026-12-07 after the close (company GlobeNewswire release); reaction session 2026-12-08, -31.89% (38.47 -> 26.2), conviction 75, 3 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: UNFI
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: UNFI earnings, 8-K Items 2.02/9.01 accepted 2026-12-08T12:02Z (pre-open); reaction session 2026-12-08, +13.85% (48.65 -> 55.39), conviction 60, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: WLY
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: WLY earnings, 8-K Items 2.02/7.01/9.01 accepted 2026-12-08T14:23Z (pre-open); reaction session 2026-12-08, +13.33% (47.05 -> 53.32), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: CYTK
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: CYTK material-agreement, 8-K Items 1.01/9.01 accepted 2026-12-08T11:06Z (pre-open); reaction session 2026-12-08, -13.27% (60.23 -> 52.24), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: MANU
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: MANU M&A-report, Telegraph report during the 2026-12-08 session (intraday; secondary timing); reaction session 2026-12-08, +13.90% (21.3 -> 24.26), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: SAIL
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: SAIL earnings, 8-K Items 2.02/9.01 accepted 2026-12-08T12:10Z (pre-open); reaction session 2026-12-08, +11.12% (23.57 -> 26.19), conviction 60, 2 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: APP
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: APP analyst-rating, Stifel initiation published pre-open 2026-12-08; reaction session 2026-12-08, +11.40% (389.04 -> 433.38), conviction 45, 2 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: OC
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: OC activist, Ancora stake disclosure during the 2026-12-08 session (intraday); reaction session 2026-12-08, +9.52% (119.81 -> 131.22), conviction 60, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: CMCSA
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: CMCSA analyst-rating, Wolfe Research upgrade published pre-open 2026-12-08; reaction session 2026-12-08, +8.55% (25.16 -> 27.31), conviction 45, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: THO
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: THO earnings, 8-K Items 2.02/7.01/9.01 accepted 2026-12-08T11:32Z (pre-open); reaction session 2026-12-08, -7.17% (73.34 -> 68.08), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: AZO
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: AZO earnings, 8-K Items 2.02/9.01 accepted 2026-12-08T11:55Z (pre-open); reaction session 2026-12-08, -6.74% (3237.06 -> 3018.95), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: WFRD
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: WFRD M&A-acquirer, 8-K Item 7.01 accepted 2026-12-08T13:19Z (pre-open); reaction session 2026-12-08, +6.98% (76.84 -> 82.2), conviction 45, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: LYFT
  strategy: B
  qualifying_event_date: 2026-12-08
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: LYFT analyst-rating, MoffettNathanson downgrade published pre-open 2026-12-08; reaction session 2026-12-08, -6.89% (16.55 -> 15.41), conviction 45, 2 prior >=5% session(s) in window; qualifying_event_date 2026-12-08; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: SEZL
  strategy: B
  qualifying_event_date: 2026-12-07
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: SEZL insider-sale-plan, SC 13D/A accepted 2026-12-07T23:10Z (after the close); reaction session 2026-12-08, -6.25% (159.27 -> 149.31), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: ALB
  strategy: B
  qualifying_event_date: 2026-12-07
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: ALB restructuring, 8-K Items 2.05/2.06/7.01 accepted 2026-12-07T22:15Z (after the close); reaction session 2026-12-08, -5.58% (84.42 -> 79.71), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: TOL
  strategy: B
  qualifying_event_date: 2026-12-07
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate: TOL earnings, 8-K Items 2.02/9.01 accepted 2026-12-07T21:39Z (after the close); reaction session 2026-12-08, -5.48% (144.64 -> 136.71), conviction 60, 0 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: FRHC
  strategy: B
  qualifying_event_date: 2026-12-04
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate (gated re-check): FRHC enforcement, SEC release during the 2026-12-04 session (intraday); reaction session 2026-12-04, -25.40% (175.62 -> 131.01), conviction 75, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-04; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: IEP
  strategy: B
  qualifying_event_date: 2026-12-04
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate (gated re-check): IEP credit-event, Bloomberg report during the 2026-12-04 session (intraday); reaction session 2026-12-04, -18.53% (2.86 -> 2.33), conviction 60, 5 prior >=5% session(s) in window; qualifying_event_date 2026-12-04; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: MOD
  strategy: B
  qualifying_event_date: 2026-12-04
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate (gated re-check): MOD M&A-report, Bloomberg report after the 2026-12-04 close; reaction session 2026-12-07, +32.59% (142.59 -> 189.06), conviction 60, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-04; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: VERA
  strategy: B
  qualifying_event_date: 2026-12-07
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate (gated re-check): VERA analyst-rating, BofA downgrade published pre-open 2026-12-07; reaction session 2026-12-07, -8.82% (35.04 -> 31.95), conviction 45, 3 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: thesis
  ticker: RBLX
  strategy: B
  qualifying_event_date: 2026-12-07
  source_research_screen_id: 664c2839-3325-49ec-a87f-c839cd7659e9
  detail: "Strategy B thesis candidate (gated re-check): RBLX analyst-rating, BofA upgrade published pre-open 2026-12-07; reaction session 2026-12-07, +7.97% (59.74 -> 64.5), conviction 45, 1 prior >=5% session(s) in window; qualifying_event_date 2026-12-07; 10-trading-day entry window from the anchor. Full thesis construction required in a separate session per Strategy.md."
- action: add
  ticker: ARQT
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "ADD candidate (Strategy B, strengthened conviction): ARQT positive Phase 2 PoC for ZORYVE foam 0.3% in vitiligo (8-K Item 8.01 accepted 2026-12-08T21:20Z, after the close), advancing to a registrational program; existing tranche B:ARQT:2026-11-15 (thesis ref 561f9ff6-a276-42e8-a506-9484be51f54c), close 30.22 vs tranche cost 28.20; at-entry invalidation criteria confirmed UNBREACHED. Full thesis construction required in a separate session, same rigor as a first entry, per Strategy.md 'Adding to an existing position'."
```
