2026-12-06
<!-- d1_scan_through_utc: 2026-12-06T22:41:25Z -->

# Daily Market Development Scan — sessions 2026-11-25 → 2026-12-04 (catch-up), run 2026-12-06 (Sun)

Scan window: 2026-11-24 15:35 MT → 2026-12-06 15:41 MT (**~12 days, a multi-session gap**). The start is the prior `Daily.md` marker `2026-11-24T22:35:00Z`; git agrees (last Daily.md commit 2026-11-24T22:38:04Z). No D1 ran from 11-25 to 12-05: the fleet halted on 11-25 when the IBKR connector refused its sign-in (incident `9719db60`). This scan covers seven sessions: 11-25, 11-27 (half day after Thanksgiving), 11-30, 12-01, 12-02, 12-03 and 12-04.

SCAN MODE: ROUTER-GATED for A (DO-NOT-ACTIVATE), B (DO-NOT-ACTIVATE, div-B-202611-3), D (DO-NOT-ACTIVATE) and E (DO-NOT-ACTIVATE, div-E-202611-3), read live from `state.current_regime` (unchanged since 11-24, because D2a/AR_orc have not run since). The single-name screen therefore runs in ROUTER-GATED mode. C is `HYBRID ACTIVATE (FOMC-only)`, so only its carve-out class is evaluated.

- **Indices (IBKR closes).** Over the window, SPY went 718.78 (11-24) → 739.18 (12-03) → **728.08 (12-04, −1.50%)**, and SPX went 7,201.09 → 7,405.98 → **7,297.07 (−1.47%; delayed index bar)**. The week of 11-23 was the S&P's best since April 2025 (+5.6%, portfolio-terminal), after Nvidia reinstated its CEO. The week to 12-04 was flat (S&P −0.01%). On 12-04 the Nasdaq Composite fell 2.37% and the Philadelphia semiconductor index (SOX) about 6.4% (CNBC, The Edge).
- **Volatility.** VIX 26.36 (11-24) → 18.46 (12-03) → **21.67 (12-04)** (IBKR CBOE bars, delayed). It closed below 25 from 11-27 onward, i.e. out of the HIGH band. D2a and D2 classify that; D1 does not.
- **What drove it.**
  - Fri 12-04 was an AI-hardware rout (NVDA −7.81%, AVGO −7.82%, AMD −8.0%, CRWV −12.2%; XLK −3.76%), on three things:
    - The WSJ reported OpenAI ended November about 20% below its Q4 revenue target.
    - Nvidia filed an NT 10-Q (21:45Z) after an independent-director investigation of relationships involving its CEO.
    - November payrolls printed −6k against about +90k consensus (unemployment 4.0%).
  - Health care, real estate and staples rose.
- **Rates, FX, crypto (secondary).** 10-year about 5.02% on 12-04 (−5bp on the jobs miss; about 5.06% on 12-01); DXY about 104.9. Bitcoin collapsed: about −11 to −14% on 12-03 to about $50.9k after an NSA/CISA statement on AI cryptanalysis, then below $50k on 12-04 (CNBC, Bloomberg, AFP).
- **Oil.** Brent (BZUSD, provisional same-evening read) **91.63 on 2026-12-04**, against 92.94 on 2026-12-03 in the same FMP series (−1.31). Wires attribute 12-04 to the jobs miss and US inventory builds. Series over the window: 91.40 (11-24), 94.61, 90.84, 90.44, 94.79, 95.33, 92.94, 91.63.
- **Breadth.** **60.27** for 12-04 (Barchart `$S5TH`; ChartRow 299/496 = 60.28% for the same session), up from 53.47 on 11-24. See EQUITY-BREADTH OBSERVATION.

## TL;DR

- **Exits triggered: 1 — SYY (B).** It reached its $81 convergence target: closed 83.38 on 12-04, and first at or above the target on 11-25 (81.77). The kill flags are all FALSE. MCY's criterion-5 review line ($79) is engaged (close 78.63) as a review trigger, not an exit; see RISK.
- **New entry candidates: none routed as thesis handoffs.** B is DO-NOT-ACTIVATE, so the screen ran router-gated. 37 names passed across the 12-04 session and the six never-screened gap sessions, and go to the B new-entry index (W2 ranks). LIND is deal-pinned ($41 cash).
- **Add candidates: none (0 of 26).** B and D read DO-NOT-ACTIVATE; ANDE and MCY are declined at the hard gate; SYY is an exit.
- **Watchlist: 37 changes.** ADD the passes to the Strategy B new-entry index.
- **Regime review: no D1 flag.** No Gulf event in the window clears the oil leg over its two-session window, and no resolution event exists. The measured VIX exit from HIGH is D2's to log.

Park: VOO-only pin verified

Paper book (J): 120 calls, 548/30 realized, net_mu -0.53%, ready=FALSE

## DEVELOPMENTS

### 1. Market-wide breaking events

**AI-complex shock, 12-03/12-04.**
- **12-03.** Jensen Huang testified to the Senate Banking Committee on export controls and said chips are being smuggled into China (NYT).
- **12-04, OpenAI.** The WSJ reported OpenAI ended November at about $50B annualized revenue, roughly 20% below its Q4 internal target, after a weak model debut (via CNBC).
- **12-04, Nvidia.** It filed an NT 10-Q (EDGAR, accepted 2026-12-04 21:45Z), delaying its quarterly report while independent directors investigate relationships involving the CEO and a former sales chief, possible export-control breaches and material weaknesses in internal control (CNBC, PBS).
- **12-04, market.** Neoclouds, optical, EMS, memory and crypto-miners sold off with the chips (see screen).

**Crypto / post-quantum.**
- **12-02/12-03.** NSA, CISA and the White House cyber office said AI "discoveries" affect cryptography in use and urged faster post-quantum migration. A joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed it (CoinDesk 12-03).
- **Bitcoin.** About −11 to −14% on 12-03 and about −10% more on 12-04 (CNBC, Bloomberg, AFP).
- **Equities.** MSTR −9.24%, COIN −6.22% and the miners fell 7–15% on 12-04.

**Trade.** On 11-25 USTR issued Section 301 determinations on 14 economies with proposed tariffs: EU 15%; Japan, Korea, Switzerland and Taiwan up to 15%; China up to 20% (40% alternative); Vietnam up to 35%; India up to 25%. Comments are due 2027-01-05 and hearings start 2027-01-25. These are proposals, not final (Reuters). The S&P fell as much as 3.2% intraday that day before closing −0.25%.

**Iran / Hormuz / Gulf (channel: US blockade of Iranian ports plus Iran's restriction of Hormuz).** The window is entirely escalation or stalemate. There is **no ceasefire, settlement, blockade lift or sanctions removal in force.**
- 11-25/26: IRGC mine claims; UKMTO projectile hits near tankers off Khasab and Dubai. On 11-26 an Iranian drone attack on Kuwait reportedly killed two Italian technicians (Iran denies; JINSA via Reuters).
- 11-30: Houthis claim an attack on Saudi Arabia's Jeddah port (Reuters).
- 12-01: the IRGC claims three tankers mined north of Musandam (Reuters).
- 12-02: NYT reports the most intense US–Iran clashes at Hormuz since summer: US strikes on air-defense and cruise-missile sites almost every other day, and at least 15 commercial ships hit in mid/late November. Iran's armed-forces chief threatened regional energy infrastructure (Reuters 12-03). Treasury proposed cutting UBL's UAE branches from correspondent banking, a new sanctions action (JINSA 12-04).
- 12-03: a Houthi cruise missile fired at Riyadh was destroyed. CENTCOM says the blockade has redirected 163 vessels (Reuters, JINSA).
- 12-04: Iran's security-council chief said Hormuz stays closed until its seven conditions are met; a tanker caught fire 9nm off the UAE (JINSA). Congress is discussing Iran-operation limits in a Pentagon bill (CNN 12-03): narrative only.
- **Context discrepancy, from one source.** JINSA dates the blockade's reimposition to 07-14, while the standing regime record dates the structure's opening to 09-09. This does not affect any verdict here; it is left for M1R.

**M&A over $10B.** Bloomberg (12-04, single-sourced, not announced) reports Samsung in advanced talks to buy Modexus Solutions for about $15B in cash. Signed deals in the screen: Lindblad/Latitude ($41 cash) and Kinetik/Targa (stock plus cash).

No material bankruptcies or disasters found.

### 2. Scheduled events that resolved in the window

- **Macro.**
  - **11-25:**
    - October PCE +0.3% m/m, 3.8% y/y (in line).
    - Core PCE 3.3% y/y, +0.1pt above consensus (BEA via CNBC/PNC).
    - Q3 GDP second estimate revised to 4.3% from 3.4% (PNC).
  - **11-30 and 12-01..03:**
    - ISM manufacturing 55.4 (previous 55.5).
    - ISM services 55.8 (previous 54.5) (Vistamark, single-sourced).
  - **12-04, November payrolls:**
    - −6k vs about +90k consensus; private +6k; September/October revised down a combined 78k.
    - Unemployment 4.0% (consensus 4.1%), as the labor force fell 178k; AHE +0.2% m/m, 3.0% y/y.
    - Yields fell (Econvitals, CNBC).
  - **Jobless claims:** not found in this sweep.
- **Central banks.**
  - **Fed.** No decision in the window. FOMC 12-08/09 is priced about 95.6% for a 25bp **hike** to 4.00–4.25% (CME FedWatch after the 12-04 close; all 93 Reuters-poll economists). Waller said 50bp is "probably necessary" (11-18). November CPI is due 12-10.
  - **BoJ.** Ueda (11-30) said December is live (OIS about 86% for a hike).
  - BoC (12-09), ECB, BoE, RBA and SNB decisions are all after the window.
- **Earnings (≥$2B).** The key-less Nasdaq calendar lists:
  - 11-25: DE, LI.
  - 11-30: RBRK.
  - 12-01: MRVL, OKTA, NTAP, CPRT, CRDO, MDB, GTLB, HQY, BOX, ASAN, VSTS and others.
  - 12-02: CRM, SNOW, FIVE, DCI, M, AEO, SIG and others.
  - 12-03: RY, TD, VEEV, KR, DG, ULTA, IOT, DOCU, GWRE, COO, HRL, S, TTAN, PATH, VSXY, PVH, SAIC and others.

  Every print used in the screen was verified against the issuer's own filing (EDGAR acceptance time and stated fiscal period; table below). Calendar names with no in-window filing are not treated as printed.
- **FDA / clinical.**
  - 11-30: Summit's ivonescimab Phase III HARMONi-3 (squamous NSCLC) was positive; 8-K 8.01 at 14:13Z.
  - 12-01: Vaxcyte reported its Phase 2 dose-finding readout; the stock fell 23%.
  - 12-02: argenx's empasiprubart Phase 3 EMPASSION (MMN) was positive; 6-K exhibit.
  - 12-04: Genmab and AbbVie expect a delay to the US submission of epcoritamab plus R-CHOP in 1L DLBCL after FDA pre-submission feedback; 6-K exhibit, 18:09Z.
  - No PDUFA outcome in the window was resolved against the FDA's own page; none is asserted.

### 3. Large single-name moves — AI-significance screen, ROUTER-GATED mode (B DO-NOT-ACTIVATE)

**Population and method.**
- **Universe.** All 2,105 US-listed names ≥$2B on the key-less Nasdaq screener list.
- **Discovery.** 2,092 measured from the key-less Nasdaq historical endpoint over 11-18..12-04 (fetched 12-06, so these are final closes). That covers **every session of the gap**, not just 12-04.
- **Events.** From one scripted EDGAR `data.sec.gov/submissions` batch over all 622 issuers with a ≥4.75% session, plus held names, and primary 8-K/6-K/exhibit text for 33 filings. No per-name Parallel search, news fetch or FMP news.
- **Measurement.** Every passed and notable item was measured on **IBKR ONE_DAY regular-session closes**. All 41 IBKR series matched the Nasdaq closes within 2%.

**Target session 12-04.** 169 names moved ≥5%, overwhelmingly the AI-hardware / semiconductor / neocloud / quantum / crypto-miner / optical selloff, with no own filing. Eight passed on own events. **The six never-screened gap sessions** were itemized only where the issuer had its own filing. Counts: 2026-11-25: 87 moved >=5%, 7 with an own filing, 4 passed; 2026-11-27: 195 moved >=5%, 13 with an own filing, 0 passed; 2026-11-30: 150 moved >=5%, 10 with an own filing, 2 passed; 2026-12-01: 185 moved >=5%, 16 with an own filing, 5 passed; 2026-12-02: 90 moved >=5%, 11 with an own filing, 10 passed; 2026-12-03: 134 moved >=5%, 15 with an own filing, 8 passed. Those >=5% name-sessions with no own filing are counted, not named — an explicit coverage limit of this catch-up.

| Name | Reaction session | Anchor (release) | Move (IBKR closes) | Conv. | Why |
|---|---|---|---|---|---|
| ULTA | 2026-12-04 | 2026-12-03 (2026-12-03T21:07Z) | +5.88% (636.45 → 673.89) | 60 | Ulta Beauty Q3 results after the 12-03 close; +5.88% while XLY fell 0.68%, a moderate own-information reaction for a low-volatility retailer. |
| TTAN | 2026-12-04 | 2026-12-03 (2026-12-03T21:06Z) | +8.08% (71.32 → 77.08) | 60 | ServiceTitan FQ3 results after the 12-03 close; +8.08% against falling software peers, after -6.86% (11-30) and -8.88% (12-03) pre-print sessions. Other >=5% sessions within the 10-session window: 2026-11-30:-6.86, 2026-12-03:-8.88. |
| S | 2026-12-04 | 2026-12-03 (2026-12-03T21:12Z) | +19.98% (26.58 → 31.89) | 75 | SentinelOne FQ3 FY27 results after the 12-03 close; +19.98% against a -3.76% XLK tape, clearly own-information and the largest software reaction of the session. Other >=5% sessions within the 10-session window: 2026-11-23:+6.90. |
| PATH | 2026-12-04 | 2026-12-03 (2026-12-03T21:13Z) | -8.50% (11.41 → 10.44) | 60 | UiPath FQ3 FY27 results after the 12-03 close (8.01 is a CEO 10b5-1 plan); -8.50% against -3.76% XLK, an own reaction amplified by sector weakness. Other >=5% sessions within the 10-session window: 2026-11-23:+8.03. |
| GWRE | 2026-12-04 | 2026-12-03 (2026-12-03T21:09Z) | -7.95% (151.1 → 139.09) | 60 | Guidewire FQ1 FY27 results after the 12-03 close; -7.95% roughly double XLK's -3.76%, so a print reaction compounded by the software selloff. Other >=5% sessions within the 10-session window: 2026-11-23:+6.23. |
| GMAB | 2026-12-04 | 2026-12-04 (2026-12-04T18:09Z) | -5.12% (59.94 → 56.87) | 60 | Genmab/AbbVie said intraday 12-04 that after FDA pre-submission feedback the US filing of epcoritamab plus R-CHOP in 1L DLBCL will be delayed for an independent data re-assessment; -5.12% while XLV rose 1.57%. Other >=5% sessions within the 10-session window: 2026-11-23:+5.08, 2026-11-24:+6.39. |
| DOCU | 2026-12-04 | 2026-12-03 (2026-12-03T21:06Z) | +15.07% (76.72 → 88.28) | 75 | FQ3 FY27 results released after the 12-03 close; first pricing session +15.07% on a day XLK fell 3.76% and software sold off, an own-information reaction against its sector. Other >=5% sessions within the 10-session window: 2026-12-03:-5.40. |
| COO | 2026-12-04 | 2026-12-03 (2026-12-03T21:25Z) | +5.68% (57.78 → 61.06) | 45 | Cooper Companies FQ4 results after the 12-03 close; +5.68% with XLV +1.57%, so part of the move is the defensive health-care rotation. |
| VSXY | 2026-12-03 | 2026-12-03 (2026-12-03T12:31Z) | -28.32% (96.63 → 69.26) | 75 | Victoria's Secret Q3 results and the wind-down of Adore Me released pre-open 12-03, so the reaction session is 12-03 (-28.32%), not the 12-04 rebound (+9.62%); a large own-information reaction. Other >=5% sessions within the 10-session window: 2026-11-30:+9.39, 2026-12-04:+9.62. |
| SNOW | 2026-12-03 | 2026-12-02 (2026-12-02T21:06Z) | -5.07% (298.75 → 283.61) | 45 | Snowflake FQ3 results plus a CFO change after the 12-02 close; -5.07% on 12-03 with product revenue reportedly +45% and guidance raised, so the reaction is modest and mixed. Other >=5% sessions within the 10-session window: 2026-11-20:-5.13, 2026-11-23:+6.46, 2026-11-30:+5.40. |
| SAIC | 2026-12-03 | 2026-12-03 (2026-12-03T11:55Z) | +12.78% (150.01 → 169.18) | 60 | SAIC FQ3 results pre-open 12-03; +12.78% for a government-services contractor, an outsized own reaction. |
| PVH | 2026-12-03 | 2026-12-03 (2026-12-03T12:03Z) | +6.06% (94.39 → 100.11) | 45 | PVH Q3 results pre-open 12-03; +6.06% for an apparel name in a mixed consumer tape. Other >=5% sessions within the 10-session window: 2026-11-23:+5.89. |
| ORA | 2026-12-03 | 2026-12-02 (2026-12-02T21:34Z) | +5.82% (88.2 → 93.33) | 45 | Ormat agreed to buy geothermal and battery-storage assets (purchase agreements of 11-25, announced 11-30, 8-K after the 12-02 close); +5.82% on 12-03, modest for an accretive acquisition. |
| NTSK | 2026-12-03 | 2026-12-02 (2026-12-02T21:10Z) | +30.76% (28.32 → 37.03) | 60 | Netskope FQ3 FY27 results after the 12-02 close; +30.76% for a recent IPO, already up three >=5% sessions in its window, so part is momentum. Other >=5% sessions within the 10-session window: 2026-11-19:+5.53, 2026-11-23:+7.90, 2026-11-27:+7.79. |
| LYCA | 2026-12-03 | 2026-12-02 (2026-12-02T21:35Z) | +13.62% (37.81 → 42.96) | 30 | Lycia Therapeutics Q3 results and a board change after the 12-02 close; +13.62% but after +7.18% and +10.69% sessions just before, so the print is a weak explanation of a run already under way. Other >=5% sessions within the 10-session window: 2026-11-30:+7.18, 2026-12-02:+10.69. |
| HRL | 2026-12-03 | 2026-12-03 (2026-12-02T22:43Z) | -11.60% (22.07 → 19.51) | 75 | Hormel FQ4 results (release dated 12-03; 8-K accepted 12-02 22:43Z after the close); -11.60% for a low-volatility staples name, an outsized own reaction. |
| NTAP | 2026-12-02 | 2026-12-01 (2026-12-01T21:05Z) | -6.78% (179.74 → 167.55) | 45 | NetApp FQ2 results after the 12-01 close; -6.78% but inside a name already swinging 5-9% on AI-hardware days (four >=5% sessions in window). Other >=5% sessions within the 10-session window: 2026-11-20:-7.36, 2026-11-23:+8.87, 2026-11-24:-5.03, 2026-12-01:+6.23. |
| MDB | 2026-12-02 | 2026-12-01 (2026-12-01T21:06Z) | -19.38% (336 → 270.88) | 75 | MongoDB FQ3 FY27 results after the 12-01 close; -19.38% on 12-02, a severe own reaction while the Nasdaq was only -0.45%. Other >=5% sessions within the 10-session window: 2026-11-23:+9.37. |
| M | 2026-12-02 | 2026-12-02 (2026-12-02T12:04Z) | -15.38% (24.78 → 20.97) | 75 | Macy's Q3 results pre-open 12-02; -15.38%, a large own reaction for a department-store name. Other >=5% sessions within the 10-session window: 2026-11-18:+6.37, 2026-11-24:+6.30. |
| HQY | 2026-12-02 | 2026-12-01 (2026-12-01T21:02Z) | +5.35% (94.27 → 99.31) | 45 | HealthEquity FQ3 results after the 12-01 close; +5.35%, a moderate reaction. |
| GTLB | 2026-12-02 | 2026-12-01 (2026-12-01T21:13Z) | +12.91% (47.57 → 53.71) | 60 | GitLab FQ3 results after the 12-01 close; +12.91% on 12-02 against a flat-to-down software tape. |
| DCI | 2026-12-02 | 2026-12-02 (2026-12-01T22:39Z) | +6.27% (85.51 → 90.87) | 45 | Donaldson FQ1 results (release dated 12-02; 8-K accepted 12-01 22:39Z after the close); +6.27% for a low-volatility industrial. |
| BOX | 2026-12-02 | 2026-12-01 (2026-12-01T21:05Z) | +8.47% (45.67 → 49.54) | 60 | Box FQ3 results after the 12-01 close; +8.47% on 12-02, an own reaction for a low-beta software name. Other >=5% sessions within the 10-session window: 2026-11-30:-5.60. |
| ASAN | 2026-12-02 | 2026-12-01 (2026-12-01T21:07Z) | -6.02% (9.63 → 9.05) | 45 | Asana FQ3 results after the 12-01 close; -6.02% on 12-02. Other >=5% sessions within the 10-session window: 2026-11-23:+5.10. |
| ARGX | 2026-12-02 | 2026-12-02 (2026-12-02T12:59Z) | +16.10% (986.78 → 1145.67) | 75 | argenx reported positive Phase 3 EMPASSION topline for empasiprubart in MMN (primary endpoint met, non-inferior to IVIg) pre-open 12-02; +16.10% for a $74B company. |
| ARE | 2026-12-02 | 2026-12-02 (2026-12-02T13:14Z) | -8.65% (43.95 → 40.15) | 60 | Alexandria Real Estate's 12-02 Investor Day disclosures (8-K 7.01 pre-open); -8.65% while XLRE rose 0.53%, an own reaction to the outlook. |
| VSTS | 2026-12-01 | 2026-12-01 (2026-12-01T12:05Z) | +8.01% (14.61 → 15.78) | 45 | Vestis FQ4 results pre-open 12-01; +8.01% for a $2.1B uniform-services name. Other >=5% sessions within the 10-session window: 2026-11-23:+5.48. |
| RBRK | 2026-12-01 | 2026-11-30 (2026-11-30T21:09Z) | -13.60% (116.73 → 100.85) | 60 | Rubrik FQ3 results after the 11-30 close; -13.60% on 12-01 while XLK rose 2.28%. Other >=5% sessions within the 10-session window: 2026-11-17:-5.05, 2026-11-18:+9.26, 2026-11-20:-6.83, 2026-11-23:+6.50, 2026-12-03:+16.40. |
| PCVX | 2026-12-01 | 2026-12-01 (2026-12-01T13:01Z) | -23.12% (65.04 → 50) | 75 | Vaxcyte's 12-01 pre-open Phase 2 dose-finding readout (described as positive topline safety and post-dose-3 IgG) met a -23.12% reaction, so the market read the immunogenicity as disappointing. Other >=5% sessions within the 10-session window: 2026-11-20:-5.09, 2026-11-24:+11.04. |
| HUT | 2026-12-01 | 2026-12-01 (2026-12-01T11:35Z) | +15.21% (56.35 → 64.92) | 60 | Hut 8 signed an AI data-center lease with a frontier-model developer and launched its first in-house AI build-out (pre-open 12-01); +15.21%. Other >=5% sessions within the 10-session window: 2026-11-18:+5.97, 2026-11-20:-17.65, 2026-11-23:+11.80, 2026-11-24:-6.09, 2026-11-27:+7.43, 2026-11-30:+7.42, 2026-12-03:-5.50, 2026-12-04:-7.97. |
| CPRT | 2026-12-01 | 2026-12-01 (2026-12-01T11:30Z) | -5.38% (31.95 → 30.23) | 45 | Copart FQ1 results pre-open 12-01; -5.38%. Other >=5% sessions within the 10-session window: 2026-12-03:-6.37. |
| SMMT | 2026-11-30 | 2026-11-30 (2026-11-30T14:13Z) | +92.00% (10.63 → 20.41) | 75 | Summit reported positive Phase III HARMONi-3 topline for ivonescimab in squamous NSCLC (8.01 at 09:13 ET 11-30); +92.00% on 11-30 and +15.04% more on 12-01 (same anchor, recorded in prior_qualifying). Other >=5% sessions within the 10-session window: 2026-11-16:-16.47, 2026-11-17:-9.73, 2026-11-20:-5.87, 2026-12-01:+15.04, 2026-12-02:+17.93. |
| KNTK | 2026-11-30 | 2026-11-30 (2026-11-30T14:22Z) | -5.66% (59.76 → 56.38) | 45 | Kinetik agreed (11-29, announced pre-open 11-30) to be acquired by Targa Resources for Targa stock plus cash, a part-stock deal so not deal-pinned; the target fell 5.66%, implying the terms disappointed holders. Other >=5% sessions within the 10-session window: 2026-11-27:+9.25. |
| URBN | 2026-11-25 | 2026-11-24 (2026-11-25T16:22Z (8-K; release dated 11-24)) | -10.33% (85.58 → 76.74) | 45 | Urban Outfitters' Q3 release is dated 11-24 (8-K filed 11-25); the 11-24 session moved +0.34%, consistent with an after-close release, and 11-25 fell 10.33%. Other >=5% sessions within the 10-session window: 2026-11-30:-8.61. |
| NTNX | 2026-11-25 | 2026-11-24 (2026-11-24T21:01Z) | -15.19% (54.59 → 46.3) | 75 | Nutanix FQ1 results plus a CEO succession plan after the 11-24 close; -15.19% on 11-25. Other >=5% sessions within the 10-session window: 2026-11-20:-5.28, 2026-11-23:+6.16, 2026-11-24:-5.16. |
| LI | 2026-11-25 | 2026-11-25 (2026-11-25T11:09Z) | +11.03% (10.7 → 11.88) | 45 | Li Auto Q3 results pre-open 11-25 ($11.5B ADR, above the $10B ADR line); +11.03%. Other >=5% sessions within the 10-session window: 2026-11-20:-7.56. |
| HPQ | 2026-11-25 | 2026-11-24 (2026-11-24T21:17Z) | +11.49% (27.94 → 31.15) | 60 | HP Inc FQ4 results after the 11-24 close; +11.49% on 11-25 for a low-volatility hardware name. |

**Deal-pinned:** LIND — Lindblad agreed (11-29, announced pre-open 11-30) to be acquired by Latitude Parent (Advance Publications-guaranteed) for $41.00 per share in cash; offer 41.00 vs close 40.43, spread 1.41%. (reaction session 2026-11-30, +24.84%, 32.49 → 40.56). No watchlist action.

- **Compact rejections, 12-04:** NO_OWN_EVENT 121, ANCHOR_UNRESOLVED 15, OWN_EVENT_PRIOR_SESSION 4, NON_COMMON_LISTING 10, OWN_EVENT_LOW_SIGNIFICANCE 4, HELD_POSITION 2, ADR_BELOW_10B 5.
- **Compact rejections, gap sessions (own filing only):** ROUTINE_FILING_ONLY 7, NEW_LISTING_POST_IPO 1, OWN_FILING_SUBSTANCE_UNESTABLISHED 8, OWN_EVENT_LOW_SIGNIFICANCE 11, ADR_OR_FOREIGN_BELOW_10B 13, NON_COMMON_LISTING 1, SAME_ANCHOR_CONTINUATION 1.
- **Below the rail on IBKR, dropped:**
  - ACHR −4.79% (12-04, restructuring 8-K)
  - CRM −4.93% (12-03, FQ3 print)
  - HRB +4.82% (12-03, Investor Day)
- Durable record: `research-screen` row `667f2f72-ec43-489b-8ad2-363cdf1bb70a` (`surfaced_count` = 37).

### 4. Sector-level moves (IBKR regular-session closes 12-03 → 12-04)

| ETF | Move | Closes | Conv. | Driver |
|---|---|---|---|---|
| XLK | −3.76% | 167.09 → 160.81 | 75 | AI-hardware/semis selloff on the OpenAI-revenue report and Nvidia's 10-Q delay; sector-specific, not beta. |
| XLV | +1.57% | 182.52 → 185.38 | 60 | Defensive rotation after the payrolls miss, led by large pharma. |
| XLRE | +1.07% | 43.89 → 44.36 | 45 | Rate-sensitive bid as the 10-year fell about 5bp. |
| XLP | +1.00% | 91.70 → 92.62 | 45 | Same defensive, lower-yield rotation. |

The other seven sector ETFs moved under 1%. Gap-session ≥1% sector moves are recorded as context only (the broad rally of 11-27, XLK +2.28% on 12-01, and the 12-03 XLC/XLE/XLF declines). Durable record: `research-screen` row `1932204c-42f2-407b-992e-007487811a78`.

### 5. Notable commentary

- Reuters strategist poll (11-24): median S&P 500 at 8,150 for end-2027. RBC (12-01): 8,050, overweight financials and health care, market-weight tech. Business Insider bank survey (12-02): average 8,638, from BofA about 7,800 to Deutsche 9,000.
- Fed: Waller's 50bp case; Musalem and Logan want several more hikes. Chair Warsh gives no forward guidance. JPM and BofA see hikes at each of the next three meetings; GS and MS see December and March.
- Nvidia CFO Kress (12-01) said there is no evidence AI spending is peaking, three days before the selloff.

## ANALYSIS — RISK TO EXISTING POSITIONS

**Mechanical exit-trigger sweep.** Swept the union of `state.current_positions` (26 tranches) and live `get_account_positions` (22 tickers plus VOO, the park). Every connector ticker is reconciled into BigQuery, so there is no reconciliation-lag position. Prices are IBKR regular-session closes for 12-04, since today is Sunday and a snapshot would only echo them.
- **SYY (B): EXIT TRIGGERED.** Target 81.00, close 83.38. No dividend drift (`state.price_level_criterion_drift` shows 0 cumulative dividend), and it was first through on 11-25 (81.77).
- **RVMD (B):** 187.32, against a 188.00 target, so not hit (0.36% short).
- **RELY (B):** 24.17 vs 24.50, not hit.
- Not hit, and well short: EXPE 258.23 vs 290 (dividend-adjusted 289.52), MTRN 209.46 vs 225 (224.855), ROK 402.62 vs 430 (428.55), IRTC 101.00 vs 111, DDOG 186.54 vs 202, ECG 88.40 vs 103, MCY 78.63 vs 96, ARQT 29.86 vs 32, NRIX 15.25 vs 19.5, SM 29.60 vs 35.5, ANDE 44.20 vs 61.5.
- **Time exits:** all B tranches 2027-01-15; none due. D has none.

**Kill-trigger sweep.** `perf.kill_flags` (as of 11-24): every flag is FALSE for B and D, including `interim_underperf_warning` and `evidence_kill`.
- Current drawdown, re-marked to the 12-04 closes with share counts held fixed (no trades since 11-24):
  - **B:** unit ≈ 1.2155 against a 1.2324 peak, **drawdown ≈ −1.4%** (engine −7.1% at 11-24).
  - **D:** unit ≈ 1.0162 against 1.1065, **≈ −8.2%** (engine −11.3%).
- Far from the −50% kill, and B is not near a doubling. `analytics.b_pairwise_correlation`: 14 positions, no qualifying pairs (NULL average), so no alert.

**Judgment invalidation criteria**, assessed against the held-position sweep (sources in the fan-out notes; none issuer-confirmed as a breach):
- **MCY (B)**
  - **Criterion 5** reads "Close below $79 (below the 11-06 low $81.78 on volume) = review trigger (no stop)". Closes were 78.36 (12-03) and 78.63 (12-04), so it is **ENGAGED as a review trigger**; volume was not verified.
  - Criteria 1–4 are NOT met: no Palisades/Eaton adverse development, no DOI action, no reserve strengthening and no AM Best/Fitch change; Fitch outlook Positive; the dividend is intact ($0.3175 payable 12-31).
  - W3 (2026-12-06) already routed MCY to further research. The criterion makes this a review, not an exit, so it is **not** an exit bullet.
  - Note: `state.price_level_criterion_drift` parses this criterion's level as 81.78, the 11-06 low quoted in the text, rather than the $79 line. This run tested against $79 directly (no dividend since entry).
- **ANDE (B).** It is still below its $52 criterion-5 review line (44.20). D2 reviewed that trigger on 11-23 and held. No HSR second request, price change, guidance cut or 45Z/45Q action was found. **NO.**
- **EXPE (B).** Criterion 2 names Gulf escalation (airspace closures, Brent/jet-fuel spike materially above WTI about $88–90). The conflict escalated, but no new airspace closures were found (UAE, Qatar and Bahrain are open). WTI was $83.15 on 12-04, below the reference. Bookings guidance is unchanged and BTIG reiterated Buy. **NO** (closest call in the book).
- **ECG (B).** Criterion 2: Georgia and Ohio governors-elect pledged data-center pauses, which are not enacted and take office 2027-01-11. Texas has an ERCOT-audit interconnection hold, not a statewide freeze on permitted projects. Criterion 4: close 88.40, far above 70.44. **NO.** Watch January.
- **IRTC (B).** At its 12-01/12-02 conferences management described the Zio MCT submission as "2027", against "1H27" earlier, which is unclear wording rather than a disclosed slip. DOJ talks are "constructive"; there was no FDA action. **NO** on the evidence available. Re-test at JPM (mid-January).
- **DDOG (B).** The largest AI customer is being assumed at its contractual minimum, not below it. Peers (Snowflake, Cloudflare) cite no slowdown. **NO.**
- **ARQT (B).** On 12-02 the FDA OPDP sent an untitled letter over promotional claims. That is not a safety, label or payer action under criterion 6. The vitiligo readout is still pending. **NO.**
- **SYY (B).** No FTC suit and no guidance change. **NO**, but the convergence exit governs.
- **NRIX, RELY, ROK, RVMD, SM, MTRN (B):** no in-window development meets any criterion. **NO.** MTRN's 8-K 5.02 (12-04) is a general-counsel retirement. Watch NRIX's ASH poster 12-13.
- **D book**
  - **GEV.** Its orders and backlog were raised at Goldman (12-03). A Rothschild Redburn downgrade on 12-04 is not a criterion.
  - **TSM.** It announced an extra $100B of US investment. November revenue is due about 12-10; a blog figure is unconfirmed.
  - **AMZN.** re:Invent expanded OpenAI on Bedrock, and $13B of converts were priced.
  - **GOOGL, ISRG, UBER:** no structural-remedy, competitor-displacement or metric event.
  - **DIS.** It filed 8-Ks for a board change and a principal-accounting-officer change. A federal injunction (11-25) halted the FCC's early renewal review of ABC licenses.
  - **RTX.** It won a $2.5B F135 sustainment award. The CR expires 12-11; nothing is enacted and no ≥10% procurement cut is visible.
  - **All D: NO.**

**Watchlist candidacy.** The 11-24 index adds (AMTM, ANF, KSS, SMTC, ADI, HPE, DY, DKS, MMED, DLTR, SNY, BBIO, CENT, CENTA, TEX, SYM) remain in their 10-session windows. Nothing in the window invalidates them; ADI and HPE traded with the 12-04 semis selloff. B stays gated, so candidacy is unchanged.

## ANALYSIS — OPPORTUNITY CHECK

Reactive-cadence strategies are A, B, C and E. **A, B and E are GATED and skipped**: no candidates, no `d1_actions` entries. The exception is B's ≥5% names, which go to the new-entry index as `watchlist` actions below; LIND is excluded as deal-pinned. **C (HYBRID, FOMC-only carve-out):** the 12-09 FOMC (day 3 of C's window) and the 12-30 minutes are already on W1's 2026-12-06 calendar (`Weekly_Catalyst_Calendar.md` §1B.1). No development in the window changes that event, so there is no new C candidate.

## ANALYSIS — ADD-CANDIDATE CHECK

Evaluated all 26 open A/B/D tranches (14 B, 12 D) on IBKR 12-04 closes over per-tranche cost; `invalidation_criteria_evaluable` is TRUE for all 26. **0 flagged.**
- B and D read DO-NOT-ACTIVATE, so no new capital goes in, adds included.
- **Declined at the hard gate:** ANDE (below its $52 review line) and MCY (below its $79 review line).
- SYY is an exit, not an add.
- Strengthened-conviction news was noted for RELY (CEO bought 50,000 shares on 11-30; Oppenheimer Outperform $30), DDOG, RVMD, AMZN and GEV. None overrides the router gate.

Durable record: `add-candidate-review` row `392354da-00c6-4b3b-9c63-5fd1456d8ea2`.

## ANALYSIS — REGIME CHECK

**Default NO; no `router_review` flag from D1.**
- **Geopolitical qualifying shock events.** The shock overlay reads `latent` (structure open since 09-09). Each escalation in the window was read over M1a's two-session Brent window (BZUSD, stored/FMP):
  - 11-25 events: P 11-24 91.40 → S1 11-25 94.61 (+3.21) → S2 11-27 90.84; no $5 up move.
  - 12-01 Musandam mine strikes: P 11-30 90.44 → S1 12-01 94.79 (+4.35) → S2 12-02 95.33 (+4.89 cumulative); below $5, so it fails on the oil leg.
  - 12-02..12-04 events: P 12-01 94.79 → 12-02 95.33 → 12-03 92.94 → 12-04 91.63; no up move.

  No source attributes FX or sovereign-spread moves to the channel in this sweep, and trade-flow evidence is mixed (Reuters/Vortexa: November Hormuz flows above 80% of pre-war). None clears an inclusion criterion as measured here.
  - The 11-23/24 event flagged PENDING on 11-24 closed its window at P 11-23 89.37 → S2 11-25 94.61 (+5.24). That flag was already logged by D2 on 11-24, and M1R (ran 2026-12-06) owns the ruling.
- **Qualifying resolution event.** None: no ceasefire, settlement, blockade lift or sanctions removal in force.
- **Measured flags (D2's to detect from D2a rows, not computed here):**
  - VIX fell out of HIGH (below 25 from 11-27; 21.67 on 12-04).
  - Breadth rose 53.47 → 60.27, which is not >10 points month-over-month.
  - Brent sits below the 101.96 midpoint.

## EQUITY-BREADTH OBSERVATION

**60.27% for session 2026-12-04** (Barchart `$S5TH`, "Quote Overview for Fri, Dec 4th, 2026", Previous Close 61.75), read Sunday 12-06, so it is settled.
- **ChartRow cross-check:** 299 of 496 eligible = 60.28%, "as of market close, Dec 4, 2026" (same session, within 0.01pp). Its day-over-day change cannot be computed, because there is no ChartRow 12-03 count on record.
- **MacroMicro weekly re-probe:** HTTP 403, so Barchart stays primary.
- Written to `events.regime_events` (`TECHNICAL_INPUT` / `EQUITY_BREADTH_PCT`, as_of 2026-12-04).
- Sessions 11-25..12-03 have no row (no D1 ran); per the idempotency rule nothing is back-filled.

## ANALYSIS — FRONTIER-LLM CAPABILITY CHECK

Sunday battery (long-context): one `hf_fs` paper search plus the `hf://papers/daily/latest` listing. The listing came back empty, and the top-5 search hits are all outside the window. NO CAPTURE.

## RECOMMENDED ACTIONS

- Exit triggered: **SYY (Strategy B)** — mechanical convergence exit. Target $81.00 (no dividend to net since entry); IBKR close 83.38 on 2026-12-04; first close at or above the target was 81.77 on 2026-11-25, so the exit has been owed since the outage began. Exit the full tranche B:SYY:2026-11-15.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ULTA - earnings, 8-K 2.02 released 2026-12-03T21:07Z; reaction session 2026-12-04, +5.88% (636.45 -> 673.89), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): TTAN - earnings, 8-K 2.02 released 2026-12-03T21:06Z; reaction session 2026-12-04, +8.08% (71.32 -> 77.08), conviction 60, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): S - earnings, 8-K 2.02/7.01 released 2026-12-03T21:12Z; reaction session 2026-12-04, +19.98% (26.58 -> 31.89), conviction 75, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): PATH - earnings, 8-K 2.02/8.01 released 2026-12-03T21:13Z; reaction session 2026-12-04, -8.50% (11.41 -> 10.44), conviction 60, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): GWRE - earnings, 8-K 2.02 released 2026-12-03T21:09Z; reaction session 2026-12-04, -7.95% (151.1 -> 139.09), conviction 60, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): GMAB - regulatory, 6-K (Ex 99.1) released 2026-12-04T18:09Z; reaction session 2026-12-04, -5.12% (59.94 -> 56.87), conviction 60, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-04.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): DOCU - earnings, 8-K 2.02 released 2026-12-03T21:06Z; reaction session 2026-12-04, +15.07% (76.72 -> 88.28), conviction 75, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): COO - earnings, 8-K 2.02 released 2026-12-03T21:25Z; reaction session 2026-12-04, +5.68% (57.78 -> 61.06), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): VSXY - earnings, 8-K 2.02/2.05/7.01 released 2026-12-03T12:31Z; reaction session 2026-12-03, -28.32% (96.63 -> 69.26), conviction 75, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): SNOW - earnings, 8-K 2.02 released 2026-12-02T21:06Z; reaction session 2026-12-03, -5.07% (298.75 -> 283.61), conviction 45, with 3 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): SAIC - earnings, 8-K 2.02 released 2026-12-03T11:55Z; reaction session 2026-12-03, +12.78% (150.01 -> 169.18), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): PVH - earnings, 8-K 2.02 released 2026-12-03T12:03Z; reaction session 2026-12-03, +6.06% (94.39 -> 100.11), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ORA - acquisition, 8-K 1.01/7.01 released 2026-12-02T21:34Z; reaction session 2026-12-03, +5.82% (88.2 -> 93.33), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): NTSK - earnings, 8-K 2.02/5.02/7.01 released 2026-12-02T21:10Z; reaction session 2026-12-03, +30.76% (28.32 -> 37.03), conviction 60, with 3 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): LYCA - earnings, 8-K 2.02/5.02 released 2026-12-02T21:35Z; reaction session 2026-12-03, +13.62% (37.81 -> 42.96), conviction 30, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HRL - earnings, 8-K 2.02 released 2026-12-02T22:43Z; reaction session 2026-12-03, -11.60% (22.07 -> 19.51), conviction 75, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): NTAP - earnings, 8-K 2.02 released 2026-12-01T21:05Z; reaction session 2026-12-02, -6.78% (179.74 -> 167.55), conviction 45, with 4 prior >=5% sessions in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): MDB - earnings, 8-K 2.02 released 2026-12-01T21:06Z; reaction session 2026-12-02, -19.38% (336 -> 270.88), conviction 75, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): M - earnings, 8-K 2.02 released 2026-12-02T12:04Z; reaction session 2026-12-02, -15.38% (24.78 -> 20.97), conviction 75, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HQY - earnings, 8-K 2.02 released 2026-12-01T21:02Z; reaction session 2026-12-02, +5.35% (94.27 -> 99.31), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): GTLB - earnings, 8-K 2.02/5.02/7.01 released 2026-12-01T21:13Z; reaction session 2026-12-02, +12.91% (47.57 -> 53.71), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): DCI - earnings, 8-K 2.02 released 2026-12-01T22:39Z; reaction session 2026-12-02, +6.27% (85.51 -> 90.87), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): BOX - earnings, 8-K 2.02 released 2026-12-01T21:05Z; reaction session 2026-12-02, +8.47% (45.67 -> 49.54), conviction 60, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ASAN - earnings, 8-K 2.02 released 2026-12-01T21:07Z; reaction session 2026-12-02, -6.02% (9.63 -> 9.05), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ARGX - clinical, 6-K (Ex 99.1) released 2026-12-02T12:59Z; reaction session 2026-12-02, +16.10% (986.78 -> 1145.67), conviction 75, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ARE - investor-day guidance, 8-K 7.01 released 2026-12-02T13:14Z; reaction session 2026-12-02, -8.65% (43.95 -> 40.15), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): VSTS - earnings, 8-K 2.02/5.02 released 2026-12-01T12:05Z; reaction session 2026-12-01, +8.01% (14.61 -> 15.78), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): RBRK - earnings, 8-K 2.02 released 2026-11-30T21:09Z; reaction session 2026-12-01, -13.60% (116.73 -> 100.85), conviction 60, with 5 prior >=5% sessions in the window; qualifying_event_date 2026-11-30.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): PCVX - clinical, 8-K 7.01/8.01 released 2026-12-01T13:01Z; reaction session 2026-12-01, -23.12% (65.04 -> 50), conviction 75, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HUT - contract, 8-K 1.01/8.01 released 2026-12-01T11:35Z; reaction session 2026-12-01, +15.21% (56.35 -> 64.92), conviction 60, with 8 prior >=5% sessions in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): CPRT - earnings, 8-K 2.02 released 2026-12-01T11:30Z; reaction session 2026-12-01, -5.38% (31.95 -> 30.23), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): SMMT - clinical, 8-K 8.01 released 2026-11-30T14:13Z; reaction session 2026-11-30, +92.00% (10.63 -> 20.41), conviction 75, with 5 prior >=5% sessions in the window; qualifying_event_date 2026-11-30.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): KNTK - M&A (target, part-stock), 8-K 1.01/7.01 released 2026-11-30T14:22Z; reaction session 2026-11-30, -5.66% (59.76 -> 56.38), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-11-30.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): URBN - earnings, 8-K 8.01 released 2026-11-25T16:22Z (8-K; release dated 11-24); reaction session 2026-11-25, -10.33% (85.58 -> 76.74), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-11-24.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): NTNX - earnings + CEO transition, 8-K 2.02/5.02/7.01 released 2026-11-24T21:01Z; reaction session 2026-11-25, -15.19% (54.59 -> 46.3), conviction 75, with 3 prior >=5% sessions in the window; qualifying_event_date 2026-11-24.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): LI - earnings, 6-K (Ex 99.1) released 2026-11-25T11:09Z; reaction session 2026-11-25, +11.03% (10.7 -> 11.88), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-11-25.
- Watchlist: ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HPQ - earnings, 8-K 2.02/7.01 released 2026-11-24T21:17Z; reaction session 2026-11-25, +11.49% (27.94 -> 31.15), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-11-24.

```yaml d1_actions
- action: exit
  ticker: SYY
  strategy: B
  qualifying_event_date: n/a
  source_research_screen_id: n/a
  detail: "EXIT TRIGGERED (mechanical, convergence target): B:SYY:2026-11-15 convergence target $81.00 reached; IBKR regular-session close 83.38 on 2026-12-04 (first close at or above target 81.77 on 2026-11-25, owed since the outage). Profit-take exit of the full tranche per Strategy B convergence rule."
- action: watchlist
  ticker: ULTA
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ULTA - earnings, 8-K 2.02 released 2026-12-03T21:07Z; reaction session 2026-12-04, +5.88% (636.45 -> 673.89), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: TTAN
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): TTAN - earnings, 8-K 2.02 released 2026-12-03T21:06Z; reaction session 2026-12-04, +8.08% (71.32 -> 77.08), conviction 60, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: S
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): S - earnings, 8-K 2.02/7.01 released 2026-12-03T21:12Z; reaction session 2026-12-04, +19.98% (26.58 -> 31.89), conviction 75, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: PATH
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): PATH - earnings, 8-K 2.02/8.01 released 2026-12-03T21:13Z; reaction session 2026-12-04, -8.50% (11.41 -> 10.44), conviction 60, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: GWRE
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): GWRE - earnings, 8-K 2.02 released 2026-12-03T21:09Z; reaction session 2026-12-04, -7.95% (151.1 -> 139.09), conviction 60, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: GMAB
  strategy: B
  qualifying_event_date: 2026-12-04
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): GMAB - regulatory, 6-K (Ex 99.1) released 2026-12-04T18:09Z; reaction session 2026-12-04, -5.12% (59.94 -> 56.87), conviction 60, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-04."
- action: watchlist
  ticker: DOCU
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): DOCU - earnings, 8-K 2.02 released 2026-12-03T21:06Z; reaction session 2026-12-04, +15.07% (76.72 -> 88.28), conviction 75, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: COO
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): COO - earnings, 8-K 2.02 released 2026-12-03T21:25Z; reaction session 2026-12-04, +5.68% (57.78 -> 61.06), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: VSXY
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): VSXY - earnings, 8-K 2.02/2.05/7.01 released 2026-12-03T12:31Z; reaction session 2026-12-03, -28.32% (96.63 -> 69.26), conviction 75, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: SNOW
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): SNOW - earnings, 8-K 2.02 released 2026-12-02T21:06Z; reaction session 2026-12-03, -5.07% (298.75 -> 283.61), conviction 45, with 3 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: SAIC
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): SAIC - earnings, 8-K 2.02 released 2026-12-03T11:55Z; reaction session 2026-12-03, +12.78% (150.01 -> 169.18), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: PVH
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): PVH - earnings, 8-K 2.02 released 2026-12-03T12:03Z; reaction session 2026-12-03, +6.06% (94.39 -> 100.11), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: ORA
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ORA - acquisition, 8-K 1.01/7.01 released 2026-12-02T21:34Z; reaction session 2026-12-03, +5.82% (88.2 -> 93.33), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: NTSK
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): NTSK - earnings, 8-K 2.02/5.02/7.01 released 2026-12-02T21:10Z; reaction session 2026-12-03, +30.76% (28.32 -> 37.03), conviction 60, with 3 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: LYCA
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): LYCA - earnings, 8-K 2.02/5.02 released 2026-12-02T21:35Z; reaction session 2026-12-03, +13.62% (37.81 -> 42.96), conviction 30, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: HRL
  strategy: B
  qualifying_event_date: 2026-12-03
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HRL - earnings, 8-K 2.02 released 2026-12-02T22:43Z; reaction session 2026-12-03, -11.60% (22.07 -> 19.51), conviction 75, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-03."
- action: watchlist
  ticker: NTAP
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): NTAP - earnings, 8-K 2.02 released 2026-12-01T21:05Z; reaction session 2026-12-02, -6.78% (179.74 -> 167.55), conviction 45, with 4 prior >=5% sessions in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: MDB
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): MDB - earnings, 8-K 2.02 released 2026-12-01T21:06Z; reaction session 2026-12-02, -19.38% (336 -> 270.88), conviction 75, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: M
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): M - earnings, 8-K 2.02 released 2026-12-02T12:04Z; reaction session 2026-12-02, -15.38% (24.78 -> 20.97), conviction 75, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: HQY
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HQY - earnings, 8-K 2.02 released 2026-12-01T21:02Z; reaction session 2026-12-02, +5.35% (94.27 -> 99.31), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: GTLB
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): GTLB - earnings, 8-K 2.02/5.02/7.01 released 2026-12-01T21:13Z; reaction session 2026-12-02, +12.91% (47.57 -> 53.71), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: DCI
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): DCI - earnings, 8-K 2.02 released 2026-12-01T22:39Z; reaction session 2026-12-02, +6.27% (85.51 -> 90.87), conviction 45, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: BOX
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): BOX - earnings, 8-K 2.02 released 2026-12-01T21:05Z; reaction session 2026-12-02, +8.47% (45.67 -> 49.54), conviction 60, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: ASAN
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ASAN - earnings, 8-K 2.02 released 2026-12-01T21:07Z; reaction session 2026-12-02, -6.02% (9.63 -> 9.05), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: ARGX
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ARGX - clinical, 6-K (Ex 99.1) released 2026-12-02T12:59Z; reaction session 2026-12-02, +16.10% (986.78 -> 1145.67), conviction 75, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: ARE
  strategy: B
  qualifying_event_date: 2026-12-02
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): ARE - investor-day guidance, 8-K 7.01 released 2026-12-02T13:14Z; reaction session 2026-12-02, -8.65% (43.95 -> 40.15), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-12-02."
- action: watchlist
  ticker: VSTS
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): VSTS - earnings, 8-K 2.02/5.02 released 2026-12-01T12:05Z; reaction session 2026-12-01, +8.01% (14.61 -> 15.78), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: RBRK
  strategy: B
  qualifying_event_date: 2026-11-30
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): RBRK - earnings, 8-K 2.02 released 2026-11-30T21:09Z; reaction session 2026-12-01, -13.60% (116.73 -> 100.85), conviction 60, with 5 prior >=5% sessions in the window; qualifying_event_date 2026-11-30."
- action: watchlist
  ticker: PCVX
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): PCVX - clinical, 8-K 7.01/8.01 released 2026-12-01T13:01Z; reaction session 2026-12-01, -23.12% (65.04 -> 50), conviction 75, with 2 prior >=5% sessions in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: HUT
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HUT - contract, 8-K 1.01/8.01 released 2026-12-01T11:35Z; reaction session 2026-12-01, +15.21% (56.35 -> 64.92), conviction 60, with 8 prior >=5% sessions in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: CPRT
  strategy: B
  qualifying_event_date: 2026-12-01
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): CPRT - earnings, 8-K 2.02 released 2026-12-01T11:30Z; reaction session 2026-12-01, -5.38% (31.95 -> 30.23), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-12-01."
- action: watchlist
  ticker: SMMT
  strategy: B
  qualifying_event_date: 2026-11-30
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): SMMT - clinical, 8-K 8.01 released 2026-11-30T14:13Z; reaction session 2026-11-30, +92.00% (10.63 -> 20.41), conviction 75, with 5 prior >=5% sessions in the window; qualifying_event_date 2026-11-30."
- action: watchlist
  ticker: KNTK
  strategy: B
  qualifying_event_date: 2026-11-30
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): KNTK - M&A (target, part-stock), 8-K 1.01/7.01 released 2026-11-30T14:22Z; reaction session 2026-11-30, -5.66% (59.76 -> 56.38), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-11-30."
- action: watchlist
  ticker: URBN
  strategy: B
  qualifying_event_date: 2026-11-24
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): URBN - earnings, 8-K 8.01 released 2026-11-25T16:22Z (8-K; release dated 11-24); reaction session 2026-11-25, -10.33% (85.58 -> 76.74), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-11-24."
- action: watchlist
  ticker: NTNX
  strategy: B
  qualifying_event_date: 2026-11-24
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): NTNX - earnings + CEO transition, 8-K 2.02/5.02/7.01 released 2026-11-24T21:01Z; reaction session 2026-11-25, -15.19% (54.59 -> 46.3), conviction 75, with 3 prior >=5% sessions in the window; qualifying_event_date 2026-11-24."
- action: watchlist
  ticker: LI
  strategy: B
  qualifying_event_date: 2026-11-25
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): LI - earnings, 6-K (Ex 99.1) released 2026-11-25T11:09Z; reaction session 2026-11-25, +11.03% (10.7 -> 11.88), conviction 45, with 1 prior >=5% session in the window; qualifying_event_date 2026-11-25."
- action: watchlist
  ticker: HPQ
  strategy: B
  qualifying_event_date: 2026-11-24
  source_research_screen_id: 667f2f72-ec43-489b-8ad2-363cdf1bb70a
  detail: "ADD to the Strategy B new-entry index (B DO-NOT-ACTIVATE, router-gated screen; W2 ranks, no thesis handoff from D1): HPQ - earnings, 8-K 2.02/7.01 released 2026-11-24T21:17Z; reaction session 2026-11-25, +11.49% (27.94 -> 31.15), conviction 60, with 0 prior >=5% sessions in the window; qualifying_event_date 2026-11-24."
```
