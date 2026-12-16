2026-W51

# Weekly Catalyst Calendar — Strategies A and C

**Run date 2026-12-15** (Tuesday, operating plane `America/Denver`, from `state.trading_day_today`). This is the **catch-up of the missed W1 slot `W1|2026-12-13`**, hosted inline by the OPS2 catch-up executor. The marker is the ISO week of today's run date, **2026-W51** (verified with Python, `date(2026,12,15).isocalendar()` = week 51). That is the same week W2/W3 stamp this cycle. The trading week in progress is Mon 2026-12-14 to Fri 2026-12-18; that is context, not the marker.

**Windows.** Strategy A: 6 months, **2026-12-15 → 2027-06-15**. **The effective confirmed-earnings horizon is 2026-12-18 (CCL), 3 days out.** Vendor coverage past it is sparse, not empty, and shortlisted names without a forward date get a per-name (E) fallback or stay undated. Strategy C: 45 days, **2026-12-15 → 2027-01-29**. The next FOMC decision is **2027-01-27** (day 43), and the December minutes are released **2026-12-30** (day 15).

**Why this run is late, and what it covers (MEASURED).** BigQuery was de-authorised on 2026-12-13 and 2026-12-14. The W1 slot of 12-13 halted with zero writes and zero metered spend (`ops/spikes/bigquery-deauth-2026-12-13-w1-halt-record.md`). The previous W1 completion is **2026-12-06 (2026-W49)**, so **ISO week 2026-W50 has no calendar of its own**. This file covers the gap: "Resolved since the last W1" spans 2026-12-07 to 2026-12-15, and every forward row is re-dated from 2026-12-15 (multi-period output rule: current-period marker).

**Standing FMP constraint.** The plan tier gives only a sparse mega-cap sample of earnings dates (`FMP-earn-horizon`, `OWNER_ACTIONS.md`). That is a standing constraint and is deliberately NOT re-alerted. Bulk enumeration (screener, `directory.*`, batch-quote) is also plan-gated, also standing, also not re-alerted.
- FMP `calendar/earnings-calendar` was pulled in **4 chunks of at most 60 days** (12-15→02-13, 02-13→04-14, 04-14→06-13, 06-13→06-15): **61 + 15 + 1 + 0 = 77 rows**, no overlap rows to dedupe.
- The last near-term row is **CCL on 2026-12-18**, the same terminal date as W47 and W49 (tenth week of the same horizon). Nothing is listed **2026-12-19 → 2027-01-06** (TLRY 01-07 is the next row). After that come the January–February mega-cap rows, the last dense day is 2027-02-25, and **FUBO 2027-04-30** is the last row. Horizon unchanged: no new information for the run note.
- The near term was enumerated from the **Nasdaq key-less per-day calendar** (D1 ENUMERATION SOURCE PIN): every weekday 2026-12-07 → 2027-01-29 (35 fetches, all HTTP 200), **353 rows at market cap ≥ $2B**.

**D1 BOUNDARY (MEASURED, `events.decision_log`).** D1 has durable `research-screen` records for every session since the last W1: sessions 12-04 (run 12-06), 12-07, 12-08, 12-09, 12-10, 12-11 (degraded run 12-13, landed 12-15), 12-14 (degraded, landed 12-15) and 12-15. **D1 was not genuinely unavailable this cycle**, so the D1-unavailable exception does not apply. What D1 already identified is reused with its record id: the 12-04/12-07 AI-hardware selloff and the OpenAI revenue report (`1932204c`, `c4b696f7`, `fee2b581`), ADBE's pre-print -5.7% (`6f1bc18e`, `32912187`), the 12-10 Nscale/Nvidia-10-Q rout and Broadcom holding up on its raised FY27 AI outlook (`9ad46be3`), the 12-11 semis rebound with AVGO +8.7% and MU +6.6% (`52fb5134`), the 12-14 chip selloff ahead of Oracle (`570433c6`), ORCL about +10% on its FQ2 beat and NVDA at a 2026 low on the China shipment halt (`7c1587e6`, `25ad3356`). The FOMC, PPI and Oracle outcomes are taken from D1's 2026-12-15 DEVELOPMENTS (`Daily.md`). **One caveat:** D1's earlier per-day DEVELOPMENTS text lives only in `Daily.md`, which each D1 run overwrites, so the issuer figures for the dated W1 shortlist catalysts that resolved in the window (AVGO, ADBE, NVDA 10-Q, FOMC/SEP detail, CORT, COGT, LLY) were confirmed with one issuer-source check each. That is a date-confirmation check, not a second news scan.

**The Friday-session gap (structural, weekly).** Not applicable in shape this cycle: the run is on a Tuesday, after D1's 12-15 run. Prices are closed from IBKR regular-session bars through **2026-12-15**.

**Metered calls this run: 4 FMP + 14 Parallel. No SEARCH GUARD event** (no tool failure, no 429/quota text, no zero-result pair). One `ops.web_calls` row is written per call.
- FMP: 4 `calendar/earnings-calendar` chunk calls.
- Parallel: 14 `web_search`, 0 `web_fetch`.
- Nasdaq `curl`-equivalent fetches (key-less) and IBKR reads are unmetered and owe no telemetry row.

**CATALYST-GATE (Rev 52): the gate date is 2026-12-15 (today).**
- (a): completed `M1a` = **1** and `M1b` = **1** in December (both run_date 2026-12-06, completed 2026-12-07 04:31Z / 05:21Z). So (a) = next month's first trading day per `state.market_calendar` = **2027-01-04** (01-01 is New Year's Day, 01-02/03 a weekend).
- (b): one open `PENDING_REGIME_REFRESH` `regime-refresh` item, **`regime-refresh-20261215`, due 2026-12-15** (written by D2a 22:48Z, triggers `breadth_mom_drop_gt10` and `vix_regime_high`, run start 2026-12-10).
- (c): the REFRESH REQUEST query returned **1 row** (`vix_regime_high`, `trigger_run_start` 2026-12-15, logged 2026-12-15 23:19:33Z, from D2's 12-15 router review `c3dd7920`). Because (b) found an open item, **(c) does not apply** (spec: "if it returns a row and (b) found no open item").
- Result: earliest(2027-01-04, 2026-12-15, n/a) = **2026-12-15**. **0 SPENT-BY-GATE, 58 GATE-SURVIVING.** Details in PART 2A.

## PART 1A — Strategy A universe, 6-month window (2026-12-15 → 2027-06-15)

Tags: **(C)** issuer-confirmed (**(C-secondary)** = issuer notice seen through a copy or a search excerpt); **(E)** estimated/vendor; **(T)** tentative. A calendar date is a schedule, never evidence that a print happened. Page-derived text appears only as extracted facts with source URLs.

### 1A.0 — Coverage header

**FMP shape (MEASURED, 4 chunks, pulled 2026-12-16 ~04:20Z):**

| Chunk / span | Rows | Notes |
|---|---|---|
| C1 2026-12-15 → 2027-02-13 | 61 | NKE 12-17, CCL 12-18, dead zone, TLRY 01-07, then 58 rows 01-12 → 02-12 (DAL first, MRNA last) |
| C2 2027-02-13 → 2027-04-14 | 15 | WMT 02-18, LCID 02-23, NVDA/ZM 02-24, BIDU/ETSY/RKT 02-25, RIOT 03-01, TGT 03-02, BILI/COST 03-04, NIO 03-09, **ADBE 03-11**, DOCU 03-16, BABA 03-18 |
| C3 2027-04-14 → 2027-06-13 | 1 | FUBO 2027-04-30 |
| C4 2027-06-13 → 2027-06-15 | 0 | nothing |

- **Terminal near-term row: CCL 2026-12-18 (3 days out). Dead zone 2026-12-19 → 2027-01-06 (19 days, zero FMP rows).** No FMP row 2027-05-01 → 2027-06-15, so the back ~6 weeks of the A window have no vendor dates (a coverage gap, not an absence of earnings).
- **FMP vs W49 (delta):** ADBE, COST, AVGO, ORCL printed and dropped out of the near rows; ADBE re-appears at **2027-03-11** and COST at **2027-03-04** (new); **NFLX 01-19 → 01-21** (now matches Netflix's own IR event page); **TLRY 01-11 → 01-07**; LCID 02-23 new; FUBO still carries two dates (02-02 and 04-30, (T)); FDX now shows 02-02 (was 03-25 in W49; treated as (T), not researched).

**Nasdaq per-day counts (MEASURED, ≥ $2B, 353 rows).** Printed since the last W1: 12-07 1, 12-08 19, 12-09 5, 12-10 7, 12-11 0, 12-14 2, 12-15 5 (39). Forward: 12-16 5, 12-17 9, 12-18 2, 12-21 0, 12-22 2, 12-23 → 01-04 0, 01-05 3, 01-06 11, 01-07 3, 01-08 0, 01-11 1, 01-12 3, 01-13 4, 01-14 5, 01-15 10, 01-19 16, 01-20 24, 01-21 8, 01-22 4, 01-25 19, 01-26 43, 01-27 73, 01-28 38, 01-29 31. **Rows in the C window 12-16 → 01-29: 314.** The 01-19 file again lists "SPCX Space Exploration Technologies Corp." ($1,996B, EPS est $0.31); it is Nasdaq-only, not in FMP, not researched, treated as unverified vendor data and not carried.

**Cross-check FMP vs Nasdaq inside 2026-12-16 → 2027-01-29 (MEASURED).** FMP has **32 rows** in the span. **24 agree on date** (NKE, CCL, DAL, C, JPM, WFC, BAC, UAL, NFLX, TSM, BA, AAL, HCA, T, META, MSFT, SBUX, TSLA, INTC, NOK, CVX, SOFI, VZ, XOM). **5 disagree**: GS (FMP 01-19, issuer per W49; Nasdaq 01-21 wrong), JNJ (FMP 01-26, issuer per W49; Nasdaq 01-20 wrong), **GE (FMP 01-21 vs Nasdaq 01-28, unresolved)**, **UNH (FMP 01-20 vs Nasdaq 01-26, unresolved)**, **GM (FMP 01-27 vs Nasdaq 01-26, unresolved)**. **3 are FMP-only**: TLRY 01-07 (below the $2B filter), V 01-28, LMT 01-26. MS: Nasdaq 01-21, issuer 01-14 per W49 (Nasdaq wrong; FMP has no MS row). C/WFC now agree on 01-14 (both vendors corrected since W49). 290 of the 314 Nasdaq rows have no FMP row at all, so FMP cannot cross-check them.

**A-queue (47 names, MEASURED census, unchanged list vs W49) vs the forward calendar.** Inside the C window (10): **MU 12-17 (C), JPM 01-14 (C)**, MSFT/META/IBM/GEV/NOW 01-27 (E), INTC 01-28 (E), XOM/CVX 01-29 (E). Beyond it (FMP): AMD 02-02, GOOGL 02-03, AMZN/AAPL 02-04, CSCO 02-10, WMT 02-18, NVDA 02-24, TGT 03-02, ADBE 03-11 (all E). Printed in the window since W49: AVGO, ADBE (12-09), ORCL (12-14). **The remaining 26 A-queue names have no FMP or Nasdaq forward date** (AKAM, AMAT, ANET, CAT, CEG, COP, CRM, CRWD, DDOG, DELL, FSLR, HD, HPE, INTU, LLY, MRK, MRVL, NBIS, NTAP, OKTA, PANW, QCOM, SMCI, SNOW, TTWO, VRTX). Of these, VRTX carries an issuer PDUFA bound (C) and LLY, QCOM, AMAT, AKAM, CRM, NTAP, ANET, COP and SMCI carry secondary or carried (E) dates (1A.2); the rest are in 1A.10.

### 1A.1 — Earnings, inside the 45-day C window (2026-12-16 → 2027-01-29)

**Enumeration.** All 314 Nasdaq forward rows ≥ $2B, dated 2026-12-16 → 2027-01-29, with no further cap cut, plus the FMP-only rows below the table. Time codes: BMO before open, AMC after close, n.s. not supplied (Nasdaq). Status **(C)** = issuer notice read this run (source in the column); **(E)** = vendor only ("+ FMP agree" where FMP carries the same date). Conflicts are flagged in the Note column; the issuer date governs where one was read. Only 7 rows are issuer-confirmed (3 (C): MU, JPM, NFLX; 4 (C-secondary): WFC, C, BAC, USB): the other rows were not searched (budget), so they are (E), not unconfirmed-by-search-failure.

| Date | Ticker | Name | Cap $B | Time | EPS est | Status / source | Note |
|---|---|---|---|---|---|---|---|
| 12-16 | JBL | Jabil Inc. | 24.0 | BMO | $3.54 | (E) Nasdaq |  |
| 12-16 | LEN | Lennar Corporation | 17.3 | AMC | $1.44 | (E) Nasdaq |  |
| 12-16 | LEN.B | Lennar Corporation | 17.3 | AMC | - | (E) Nasdaq |  |
| 12-16 | TTC | Toro Company (The) | 9.5 | BMO | $0.97 | (E) Nasdaq |  |
| 12-16 | ABM | ABM Industries Incorporated | 3.1 | BMO | $1.24 | (E) Nasdaq |  |
| 12-17 | MU | Micron Technology, Inc. | 837.8 | AMC | $38.22 | **(C)** Micron release 11-19 (call 2:30 pm MT) | **A-queue** |
| 12-17 | ACN | Accenture plc | 156.9 | BMO | $3.90 | (E) Nasdaq |  |
| 12-17 | CTAS | Cintas Corporation | 87.6 | BMO | $1.36 | (E) Nasdaq |  |
| 12-17 | NKE | Nike, Inc. | 51.3 | AMC | $0.36 | (E) Nasdaq+FMP; previews (Admirals 12-15) say after close |  |
| 12-17 | GIS | General Mills, Inc. | 16.8 | BMO | $0.95 | (E) Nasdaq |  |
| 12-17 | KEP | Korea Electric Power Corporation | 13.6 | n.s. | $1.17 | (E) Nasdaq |  |
| 12-17 | FDS | FactSet Research Systems Inc. | 10.6 | BMO | $5.03 | (E) Nasdaq |  |
| 12-17 | KMX | CarMax Inc | 7.2 | BMO | $0.40 | (E) Nasdaq |  |
| 12-17 | BB | BlackBerry Limited | 6.3 | AMC | $0.04 | (E) Nasdaq |  |
| 12-18 | CCL | Carnival Corporation Ltd. | 38.2 | BMO | $0.23 | (E) Nasdaq+FMP | W1 shortlist (not queued) |
| 12-18 | DRI | Darden Restaurants, Inc. | 26.3 | BMO | $2.26 | (E) Nasdaq |  |
| 12-22 | PAYX | Paychex, Inc. | 38.9 | BMO | $1.29 | (E) Nasdaq |  |
| 12-22 | KBH | KB Home | 2.5 | AMC | $1.19 | (E) Nasdaq |  |
| 01-05 | RPM | RPM International Inc. | 13.2 | BMO | $1.26 | (E) Nasdaq |  |
| 01-05 | AIR | AAR Corp. | 4.3 | n.s. | $1.39 | (E) Nasdaq |  |
| 01-05 | PENG | Penguin Solutions, Inc. | 2.2 | n.s. | $0.88 | (E) Nasdaq |  |
| 01-06 | STZ | Constellation Brands Inc | 23.7 | AMC | $2.74 | (E) Nasdaq |  |
| 01-06 | JEF | Jefferies Financial Group Inc. | 8.9 | n.s. | $0.79 | (E) Nasdaq |  |
| 01-06 | CAG | ConAgra Brands, Inc. | 6.4 | BMO | $0.34 | (E) Nasdaq |  |
| 01-06 | MSM | MSC Industrial Direct Company, Inc. | 6.3 | BMO | $1.28 | (E) Nasdaq |  |
| 01-06 | PSMT | PriceSmart, Inc. | 5.6 | AMC | - | (E) Nasdaq |  |
| 01-06 | ACI | Albertsons Companies, Inc. | 5.6 | n.s. | $0.61 | (E) Nasdaq |  |
| 01-06 | AZZ | AZZ Inc. | 3.7 | n.s. | $1.82 | (E) Nasdaq |  |
| 01-06 | UNF | Unifirst Corporation | 3.4 | n.s. | $2.28 | (E) Nasdaq |  |
| 01-06 | APLD | Applied Digital Corporation | 3.1 | n.s. | ($0.44) | (E) Nasdaq |  |
| 01-06 | CALM | Cal-Maine Foods, Inc. | 3.1 | BMO | - | (E) Nasdaq |  |
| 01-06 | RGC | Regencell Bioscience Holdings Limited | 2.2 | n.s. | - | (E) Nasdaq |  |
| 01-07 | AYI | Acuity Inc. | 9.2 | BMO | $4.75 | (E) Nasdaq |  |
| 01-07 | LW | Lamb Weston Holdings, Inc. | 7.0 | BMO | $0.87 | (E) Nasdaq |  |
| 01-07 | CMC | Commercial Metals Company | 5.9 | BMO | $1.65 | (E) Nasdaq |  |
| 01-11 | WDFC | WD-40 Company | 3.1 | AMC | $1.33 | (E) Nasdaq |  |
| 01-12 | BNY | The Bank Of New York Mellon Corporatio | 91.7 | n.s. | $2.36 | (E) Nasdaq |  |
| 01-12 | DAL | Delta Air Lines, Inc. | 53.8 | n.s. | $1.41 | (E) Nasdaq + FMP agree | W1 shortlist (not queued) |
| 01-12 | BMNR | BitMine Immersion Technologies, Inc. | 7.1 | n.s. | ($3.92) | (E) Nasdaq |  |
| 01-13 | INFY | Infosys Limited | 51.4 | n.s. | $0.20 | (E) Nasdaq |  |
| 01-13 | HOMB | Home BancShares, Inc. | 5.1 | n.s. | $0.65 | (E) Nasdaq |  |
| 01-13 | UCB | United Community Banks, Inc. | 3.7 | n.s. | $0.82 | (E) Nasdaq |  |
| 01-13 | FUL | H. B. Fuller Company | 2.5 | n.s. | $1.38 | (E) Nasdaq |  |
| 01-14 | JPM | J P Morgan Chase & Co | 781.0 | BMO | $5.91 | **(C)** issuer: JPMorganChase IR (results ~6:45 ET, call 8:30 ET) | **A-queue** |
| 01-14 | WFC | Wells Fargo & Company | 222.0 | BMO | $1.85 | **(C-secondary)** Wells Fargo newsroom via JorgAI 12-10 |  |
| 01-14 | C | Citigroup Inc. | 176.0 | BMO | $2.39 | **(C-secondary)** Citi events page via JorgAI 12-10 |  |
| 01-14 | SNX | TD SYNNEX Corporation | 17.4 | n.s. | $5.64 | (E) Nasdaq |  |
| 01-14 | NEOG | Neogen Corporation | 2.2 | n.s. | $0.05 | (E) Nasdaq |  |
| 01-15 | BAC | Bank of America Corporation | 305.4 | BMO | $1.12 | **(C-secondary)** BofA release 03-19 via JorgAI 12-10 |  |
| 01-15 | HDB | HDFC Bank Limited | 146.8 | n.s. | $0.41 | (E) Nasdaq |  |
| 01-15 | IBN | ICICI Bank Limited | 133.4 | n.s. | $0.43 | (E) Nasdaq |  |
| 01-15 | USB | U.S. Bancorp | 80.1 | BMO | $1.41 | **(C-secondary)** U.S. Bancorp release 11-24 via JorgAI |  |
| 01-15 | PNC | PNC Financial Services Group, Inc. (Th | 76.8 | BMO | $5.09 | (E) Nasdaq |  |
| 01-15 | STT | State Street Corporation | 41.8 | n.s. | $3.64 | (E) Nasdaq |  |
| 01-15 | MTB | M&T Bank Corporation | 27.0 | n.s. | $5 | (E) Nasdaq |  |
| 01-15 | WIT | Wipro Limited | 21.5 | n.s. | $0.04 | (E) Nasdaq |  |
| 01-15 | RF | Regions Financial Corporation | 20.3 | n.s. | $0.70 | (E) Nasdaq |  |
| 01-15 | BOKF | BOK Financial Corporation | 6.6 | n.s. | $2.57 | (E) Nasdaq |  |
| 01-19 | SPCX | Space Exploration Technologies Corp. | 1995.7 | n.s. | $0.30 | (E) Nasdaq | Nasdaq-only "Space Exploration Technologies"; not in FMP, unverified, not carried |
| 01-19 | MMM | 3M Company | 93.8 | n.s. | $2.05 | (E) Nasdaq |  |
| 01-19 | FAST | Fastenal Company | 59.5 | BMO | $0.31 | (E) Nasdaq |  |
| 01-19 | FITB | Fifth Third Bancorp | 41.3 | n.s. | $1.20 | (E) Nasdaq |  |
| 01-19 | DHI | D.R. Horton, Inc. | 37.2 | BMO | $1.33 | (E) Nasdaq |  |
| 01-19 | UAL | United Airlines Holdings, Inc. | 35.4 | n.s. | $1.29 | (E) Nasdaq + FMP agree | W1 shortlist (not queued) |
| 01-19 | IBKR | Interactive Brokers Group, Inc. | 35.3 | n.s. | $0.72 | (E) Nasdaq |  |
| 01-19 | KEY | KeyCorp | 18.6 | n.s. | $0.49 | (E) Nasdaq |  |
| 01-19 | WTFC | Wintrust Financial Corporation | 8.7 | n.s. | $3.42 | (E) Nasdaq |  |
| 01-19 | ZION | Zions Bancorporation N.A. | 7.9 | AMC | $1.70 | (E) Nasdaq |  |
| 01-19 | FNB | F.N.B. Corporation | 5.3 | n.s. | $0.47 | (E) Nasdaq |  |
| 01-19 | OZK | Bank OZK | 4.9 | n.s. | $1.50 | (E) Nasdaq |  |
| 01-19 | HWC | Hancock Whitney Corporation | 4.1 | n.s. | $1.70 | (E) Nasdaq |  |
| 01-19 | SFBS | ServisFirst Bancshares, Inc. | 3.8 | n.s. | $0.83 | (E) Nasdaq |  |
| 01-19 | NIC | Nicolet Bankshares Inc. | 3.0 | n.s. | $3.25 | (E) Nasdaq |  |
| 01-19 | SFNC | Simmons First National Corporation | 2.6 | n.s. | $0.41 | (E) Nasdaq |  |
| 01-20 | JNJ | Johnson & Johnson | 624.8 | n.s. | $2.65 | (E) Nasdaq | FMP 01-26 (issuer 01-26 per W49) -> Nasdaq wrong |
| 01-20 | SCHW | The Charles Schwab Corporation | 157.1 | n.s. | $1.71 | (E) Nasdaq |  |
| 01-20 | KMI | Kinder Morgan, Inc. | 69.1 | n.s. | $0.37 | (E) Nasdaq |  |
| 01-20 | TEL | TE Connectivity plc | 58.1 | n.s. | $3.30 | (E) Nasdaq |  |
| 01-20 | TFC | Truist Financial Corporation | 49.3 | BMO | $1.22 | (E) Nasdaq |  |
| 01-20 | TDY | Teledyne Technologies Incorporated | 29.8 | n.s. | $6.76 | (E) Nasdaq |  |
| 01-20 | CFG | Citizens Financial Group, Inc. | 22.5 | n.s. | $1.48 | (E) Nasdaq |  |
| 01-20 | HAL | Halliburton Company | 22.2 | n.s. | $0.63 | (E) Nasdaq |  |
| 01-20 | CACI | CACI International, Inc. | 16.1 | n.s. | $7.15 | (E) Nasdaq |  |
| 01-20 | RDY | Dr. Reddy's Laboratories Ltd | 12.5 | n.s. | $0.15 | (E) Nasdaq |  |
| 01-20 | PNFP | Pinnacle Financial Partners, Inc. | 12.5 | n.s. | $2.71 | (E) Nasdaq |  |
| 01-20 | ALLY | Ally Financial Inc. | 10.8 | n.s. | $1.36 | (E) Nasdaq |  |
| 01-20 | FHN | First Horizon Corporation | 9.5 | BMO | $0.54 | (E) Nasdaq |  |
| 01-20 | KNX | Knight Transportation, Inc. | 9.3 | n.s. | $0.82 | (E) Nasdaq |  |
| 01-20 | ONB | Old National Bancorp | 7.9 | n.s. | $0.66 | (E) Nasdaq |  |
| 01-20 | RLI | RLI Corp. | 5.8 | n.s. | $0.70 | (E) Nasdaq |  |
| 01-20 | MMYT | MakeMyTrip Limited | 5.4 | n.s. | - | (E) Nasdaq |  |
| 01-20 | FULT | Fulton Financial Corporation | 3.8 | n.s. | $0.59 | (E) Nasdaq |  |
| 01-20 | CVBF | CVB Financial Corporation | 3.4 | n.s. | $0.47 | (E) Nasdaq |  |
| 01-20 | BKU | BankUnited, Inc. | 2.6 | n.s. | $1.04 | (E) Nasdaq |  |
| 01-20 | BANR | Banner Corporation | 2.3 | n.s. | $1.57 | (E) Nasdaq |  |
| 01-20 | BANC | Banc of California, Inc. | 2.3 | n.s. | $0.48 | (E) Nasdaq |  |
| 01-20 | FBNC | First Bancorp | 2.3 | n.s. | $1.19 | (E) Nasdaq |  |
| 01-20 | FBK | FB Financial Corporation | 2.2 | n.s. | $1.16 | (E) Nasdaq |  |
| 01-21 | TSM | Taiwan Semiconductor Manufacturing Com | 1676.3 | n.s. | $5.17 | (E) Nasdaq + FMP agree |  |
| 01-21 | MS | Morgan Stanley | 251.1 | n.s. | $2.91 | (E) Nasdaq | Nasdaq 01-21; issuer 01-14 per W49 (JorgAI/analystbro E agree 01-14): Nasdaq wrong |
| 01-21 | NFLX | Netflix, Inc. | 244.0 | AMC | $0.67 | **(C)** Netflix IR event page: Q4 earnings interview 2027-01-21 1:45 pm PT |  |
| 01-21 | GS | The Goldman Sachs Group, Inc. | 224.5 | n.s. | $15.38 | (E) Nasdaq | FMP 01-19 (issuer per W49) vs Nasdaq 01-21: Nasdaq wrong |
| 01-21 | BLK | BlackRock, Inc. | 165.6 | n.s. | $15.49 | (E) Nasdaq |  |
| 01-21 | PLD | Prologis, Inc. | 120.8 | BMO | $1.55 | (E) Nasdaq |  |
| 01-21 | TRV | The Travelers Companies, Inc. | 76.8 | BMO | $9.73 | (E) Nasdaq |  |
| 01-21 | JBHT | J.B. Hunt Transport Services, Inc. | 20.1 | n.s. | $2.04 | (E) Nasdaq |  |
| 01-22 | SLB | SLB Limited | 63.0 | n.s. | $0.73 | (E) Nasdaq |  |
| 01-22 | ERIC | Ericsson | 33.5 | BMO | $0.23 | (E) Nasdaq |  |
| 01-22 | FCNCA | First Citizens BancShares, Inc. | 21.3 | n.s. | $51.08 | (E) Nasdaq |  |
| 01-22 | BAH | Booz Allen Hamilton Holding Corporatio | 12.6 | n.s. | $1.47 | (E) Nasdaq |  |
| 01-25 | NUE | Nucor Corporation | 55.1 | n.s. | $5.60 | (E) Nasdaq |  |
| 01-25 | BKR | Baker Hughes Company | 44.3 | n.s. | $0.65 | (E) Nasdaq |  |
| 01-25 | STLD | Steel Dynamics, Inc. | 29.4 | n.s. | $6.11 | (E) Nasdaq |  |
| 01-25 | RYAAY | Ryanair Holdings plc | 27.1 | BMO | ($0.03) | (E) Nasdaq |  |
| 01-25 | WRB | W.R. Berkley Corporation | 27.0 | n.s. | $1.19 | (E) Nasdaq |  |
| 01-25 | BRO | Brown & Brown, Inc. | 24.0 | n.s. | $0.92 | (E) Nasdaq |  |
| 01-25 | CR | Crane Company | 12.6 | n.s. | $1.85 | (E) Nasdaq |  |
| 01-25 | GGG | Graco Inc. | 11.3 | n.s. | $0.80 | (E) Nasdaq |  |
| 01-25 | AGNC | AGNC Investment Corp. | 10.3 | n.s. | $0.37 | (E) Nasdaq |  |
| 01-25 | SANM | Sanmina Corporation | 8.1 | n.s. | $2.54 | (E) Nasdaq |  |
| 01-25 | ARE | Alexandria Real Estate Equities, Inc. | 6.8 | AMC | $1.40 | (E) Nasdaq |  |
| 01-25 | WAL | Western Alliance Bancorporation | 6.6 | n.s. | $2.47 | (E) Nasdaq |  |
| 01-25 | WSFS | WSFS Financial Corporation | 3.5 | n.s. | $1.75 | (E) Nasdaq |  |
| 01-25 | AGYS | Agilysys, Inc. | 3.1 | n.s. | $0.39 | (E) Nasdaq |  |
| 01-25 | PRK | Park National Corporation | 2.8 | n.s. | $3.30 | (E) Nasdaq |  |
| 01-25 | DX | Dynex Capital, Inc. | 2.7 | n.s. | - | (E) Nasdaq |  |
| 01-25 | NBTB | NBT Bancorp Inc. | 2.3 | n.s. | $1.09 | (E) Nasdaq |  |
| 01-25 | BOH | Bank of Hawaii Corporation | 2.3 | n.s. | $1.58 | (E) Nasdaq |  |
| 01-25 | FRME | First Merchants Corporation | 2.1 | n.s. | $1 | (E) Nasdaq |  |
| 01-26 | UNH | UnitedHealth Group Incorporated | 304.5 | n.s. | $2.28 | (E) Nasdaq | FMP 01-20 vs Nasdaq 01-26: **conflict, unresolved** (alphascope E lists 01-12) |
| 01-26 | RTX | RTX Corporation | 276.8 | n.s. | $1.82 | (E) Nasdaq |  |
| 01-26 | TXN | Texas Instruments Incorporated | 239.3 | n.s. | $2.61 | (E) Nasdaq |  |
| 01-26 | UNP | Union Pacific Corporation | 168.9 | n.s. | $3.32 | (E) Nasdaq |  |
| 01-26 | NEE | NextEra Energy, Inc. | 168.4 | n.s. | $0.60 | (E) Nasdaq |  |
| 01-26 | STX | Seagate Technology Holdings PLC | 120.7 | n.s. | $8.98 | (E) Nasdaq |  |
| 01-26 | BA | Boeing Company (The) | 119.8 | n.s. | ($0.47) | (E) Nasdaq + FMP agree |  |
| 01-26 | HCA | HCA Healthcare, Inc. | 100.2 | n.s. | $8.16 | (E) Nasdaq + FMP agree |  |
| 01-26 | UPS | United Parcel Service, Inc. | 92.5 | n.s. | $2.77 | (E) Nasdaq |  |
| 01-26 | NOC | Northrop Grumman Corporation | 81.6 | n.s. | $7.97 | (E) Nasdaq |  |
| 01-26 | GM | General Motors Company | 70.2 | n.s. | $2.48 | (E) Nasdaq | FMP 01-27 vs Nasdaq 01-26: conflict, unresolved |
| 01-26 | KMB | Kimberly-Clark Corporation | 64.1 | n.s. | $1.66 | (E) Nasdaq |  |
| 01-26 | PCAR | PACCAR Inc. | 56.0 | n.s. | $1.70 | (E) Nasdaq |  |
| 01-26 | ROP | Roper Technologies, Inc. | 45.2 | n.s. | $5.98 | (E) Nasdaq |  |
| 01-26 | SYY | Sysco Corporation | 38.3 | n.s. | $1.06 | (E) Nasdaq |  |
| 01-26 | PPG | PPG Industries, Inc. | 25.9 | n.s. | $1.69 | (E) Nasdaq |  |
| 01-26 | FFIV | F5, Inc. | 22.4 | n.s. | $3.37 | (E) Nasdaq |  |
| 01-26 | PKG | Packaging Corporation of America | 21.3 | n.s. | $2.80 | (E) Nasdaq |  |
| 01-26 | SYF | Synchrony Financial | 19.2 | n.s. | $1.95 | (E) Nasdaq |  |
| 01-26 | MANH | Manhattan Associates, Inc. | 13.9 | n.s. | $0.91 | (E) Nasdaq |  |
| 01-26 | LOGI | Logitech International S.A. | 13.1 | n.s. | $1.46 | (E) Nasdaq |  |
| 01-26 | IVZ | Invesco Plc | 11.7 | n.s. | $0.79 | (E) Nasdaq |  |
| 01-26 | NXT | Nextpower Inc. | 10.9 | n.s. | $0.78 | (E) Nasdaq |  |
| 01-26 | AIT | Applied Industrial Technologies, Inc. | 10.5 | n.s. | $2.80 | (E) Nasdaq |  |
| 01-26 | INIO | INNIO N.V. | 10.1 | n.s. | $0.17 | (E) Nasdaq |  |
| 01-26 | BXP | BXP, Inc. | 10.0 | n.s. | $1.81 | (E) Nasdaq |  |
| 01-26 | UMBF | UMB Financial Corporation | 8.7 | n.s. | $3.33 | (E) Nasdaq |  |
| 01-26 | AAL | American Airlines Group, Inc. | 8.4 | n.s. | ($0.76) | (E) Nasdaq + FMP agree | W1 shortlist (not queued) |
| 01-26 | BPOP | Popular, Inc. | 8.2 | n.s. | $3.83 | (E) Nasdaq |  |
| 01-26 | CBC | Central Bancompany, Inc. | 8.0 | n.s. | $0.49 | (E) Nasdaq |  |
| 01-26 | CVLT | Commvault Systems, Inc. | 6.7 | n.s. | $0.75 | (E) Nasdaq |  |
| 01-26 | AKO.A | Embotelladora Andina S.A. | 4.4 | n.s. | - | (E) Nasdaq |  |
| 01-26 | AKO.B | Embotelladora Andina S.A. | 4.4 | n.s. | $0.71 | (E) Nasdaq |  |
| 01-26 | ENVA | Enova International, Inc. | 3.9 | n.s. | $4.47 | (E) Nasdaq |  |
| 01-26 | LRN | Stride, Inc. | 3.4 | n.s. | $2.46 | (E) Nasdaq |  |
| 01-26 | FBP | First BanCorp. | 3.2 | n.s. | $0.59 | (E) Nasdaq |  |
| 01-26 | PII | Polaris Inc. | 3.2 | n.s. | $0.44 | (E) Nasdaq |  |
| 01-26 | WSBC | WesBanco, Inc. | 3.0 | n.s. | $0.89 | (E) Nasdaq |  |
| 01-26 | RNST | Renasant Corporation | 3.0 | n.s. | $0.94 | (E) Nasdaq |  |
| 01-26 | CBU | Community Financial System, Inc. | 2.9 | n.s. | $1.20 | (E) Nasdaq |  |
| 01-26 | PFS | Provident Financial Services, Inc | 2.5 | n.s. | $0.62 | (E) Nasdaq |  |
| 01-26 | TRMK | Trustmark Corporation | 2.2 | n.s. | $1.02 | (E) Nasdaq |  |
| 01-26 | SYBT | Stock Yards Bancorp, Inc. | 2.0 | n.s. | $1.41 | (E) Nasdaq |  |
| 01-27 | MSFT | Microsoft Corporation | 3179.8 | n.s. | $4.86 | (E) Nasdaq + FMP agree | **A-queue** |
| 01-27 | META | Meta Platforms, Inc. | 1684.9 | n.s. | $8.12 | (E) Nasdaq + FMP agree | **A-queue** |
| 01-27 | TSLA | Tesla, Inc. | 1433.2 | n.s. | $0.24 | (E) Nasdaq + FMP agree |  |
| 01-27 | ASML | ASML Holding N.V. | 490.1 | n.s. | $16.98 | (E) Nasdaq |  |
| 01-27 | IBM | International Business Machines Corpor | 255.9 | n.s. | $4.63 | (E) Nasdaq | **A-queue** |
| 01-27 | LRCX | Lam Research Corporation | 218.0 | n.s. | $2.34 | (E) Nasdaq | W1 shortlist (not queued) |
| 01-27 | GEV | GE Vernova Inc. | 186.2 | n.s. | $6.93 | (E) Nasdaq | **A-queue** |
| 01-27 | APH | Amphenol Corporation | 179.6 | n.s. | $0.82 | (E) Nasdaq |  |
| 01-27 | DHR | Danaher Corporation | 157.3 | n.s. | $2.49 | (E) Nasdaq |  |
| 01-27 | T | AT&T Inc. | 151.9 | BMO | $0.53 | (E) Nasdaq + FMP agree |  |
| 01-27 | PGR | Progressive Corporation (The) | 127.5 | n.s. | $4.05 | (E) Nasdaq |  |
| 01-27 | ADP | Automatic Data Processing, Inc. | 121.7 | n.s. | $2.91 | (E) Nasdaq |  |
| 01-27 | SBUX | Starbucks Corporation | 119.1 | n.s. | $0.75 | (E) Nasdaq + FMP agree |  |
| 01-27 | SCCO | Southern Copper Corporation | 115.1 | n.s. | $1.97 | (E) Nasdaq |  |
| 01-27 | GD | General Dynamics Corporation | 100.8 | n.s. | $4.52 | (E) Nasdaq |  |
| 01-27 | WM | Waste Management, Inc. | 95.1 | n.s. | $2.07 | (E) Nasdaq |  |
| 01-27 | GLW | Corning Incorporated | 86.4 | n.s. | $0.98 | (E) Nasdaq |  |
| 01-27 | NOW | ServiceNow, Inc. | 81.0 | n.s. | $0.62 | (E) Nasdaq | **A-queue** |
| 01-27 | ELV | Elevance Health, Inc. | 78.9 | n.s. | $2.10 | (E) Nasdaq |  |
| 01-27 | CP | Canadian Pacific Kansas City Limited | 77.7 | n.s. | $1.14 | (E) Nasdaq |  |
| 01-27 | URI | United Rentals, Inc. | 63.6 | n.s. | $13.90 | (E) Nasdaq |  |
| 01-27 | HONA | Honeywell Aerospace Inc. | 51.4 | n.s. | $2.12 | (E) Nasdaq |  |
| 01-27 | MSCI | MSCI Inc. | 45.2 | n.s. | $5.12 | (E) Nasdaq |  |
| 01-27 | TEVA | Teva Pharmaceutical Industries Limited | 45.0 | BMO | $0.64 | (E) Nasdaq |  |
| 01-27 | UMC | United Microelectronics Corporation | 31.2 | n.s. | $0.19 | (E) Nasdaq |  |
| 01-27 | RJF | Raymond James Financial, Inc. | 28.8 | n.s. | $3.30 | (E) Nasdaq |  |
| 01-27 | OTIS | Otis Worldwide Corporation | 26.6 | n.s. | $1.09 | (E) Nasdaq |  |
| 01-27 | CLS | Celestica, Inc. | 25.4 | n.s. | $3.46 | (E) Nasdaq |  |
| 01-27 | LVS | Las Vegas Sands Corp. | 23.5 | n.s. | $0.75 | (E) Nasdaq |  |
| 01-27 | ARXS | Arxis, Inc. | 23.2 | n.s. | $0.22 | (E) Nasdaq |  |
| 01-27 | LUV | Southwest Airlines Company | 20.6 | n.s. | $0.72 | (E) Nasdaq |  |
| 01-27 | GIB | CGI Inc. | 17.3 | n.s. | $1.64 | (E) Nasdaq |  |
| 01-27 | CHRW | C.H. Robinson Worldwide, Inc. | 16.6 | n.s. | $1.59 | (E) Nasdaq |  |
| 01-27 | NLY | Annaly Capital Management Inc. | 14.1 | n.s. | $0.78 | (E) Nasdaq |  |
| 01-27 | NVR | NVR, Inc. | 13.8 | n.s. | $96.83 | (E) Nasdaq |  |
| 01-27 | TXT | Textron Inc. | 13.7 | n.s. | $1.81 | (E) Nasdaq |  |
| 01-27 | FICO | Fair Isaac Corporation | 13.3 | n.s. | $8.42 | (E) Nasdaq |  |
| 01-27 | ELS | Equity Lifestyle Properties, Inc. | 12.2 | n.s. | $0.82 | (E) Nasdaq |  |
| 01-27 | LII | Lennox International, Inc. | 12.2 | n.s. | $3.44 | (E) Nasdaq |  |
| 01-27 | SEIC | SEI Investments Company | 11.8 | n.s. | $1.67 | (E) Nasdaq |  |
| 01-27 | SF | Stifel Financial Corporation | 9.4 | n.s. | $1.86 | (E) Nasdaq |  |
| 01-27 | LFUS | Littelfuse, Inc. | 9.2 | n.s. | $5.15 | (E) Nasdaq |  |
| 01-27 | HLI | Houlihan Lokey, Inc. | 9.1 | n.s. | $2.02 | (E) Nasdaq |  |
| 01-27 | TTEK | Tetra Tech, Inc. | 9.1 | n.s. | $0.37 | (E) Nasdaq |  |
| 01-27 | EAT | Brinker International, Inc. | 9.0 | n.s. | $3.23 | (E) Nasdaq |  |
| 01-27 | LEVI | Levi Strauss & Co. | 8.4 | n.s. | $0.38 | (E) Nasdaq |  |
| 01-27 | VIAV | Viavi Solutions Inc. | 7.6 | n.s. | $0.46 | (E) Nasdaq |  |
| 01-27 | PB | Prosperity Bancshares, Inc. | 7.6 | n.s. | $1.69 | (E) Nasdaq |  |
| 01-27 | EDU | New Oriental Education & Technology Gr | 7.2 | n.s. | $0.38 | (E) Nasdaq |  |
| 01-27 | VFC | V.F. Corporation | 7.0 | n.s. | $0.64 | (E) Nasdaq |  |
| 01-27 | AXS | Axis Capital Holdings Limited | 6.9 | n.s. | $3.08 | (E) Nasdaq |  |
| 01-27 | NFG | National Fuel Gas Company | 6.5 | n.s. | $1.87 | (E) Nasdaq |  |
| 01-27 | AVT | Avnet, Inc. | 6.0 | n.s. | $4.01 | (E) Nasdaq |  |
| 01-27 | JMKE | Jersey Mike's Subs Inc. | 5.9 | n.s. | $0.15 | (E) Nasdaq |  |
| 01-27 | HXL | Hexcel Corporation | 5.9 | n.s. | $0.63 | (E) Nasdaq |  |
| 01-27 | LSTR | Landstar System, Inc. | 5.0 | n.s. | $1.53 | (E) Nasdaq |  |
| 01-27 | PLXS | Plexus Corp. | 4.9 | n.s. | $2.24 | (E) Nasdaq |  |
| 01-27 | BMI | Badger Meter, Inc. | 4.5 | n.s. | $1.25 | (E) Nasdaq |  |
| 01-27 | MUR | Murphy Oil Corporation | 3.9 | n.s. | $1.24 | (E) Nasdaq |  |
| 01-27 | CVSA | Covista Inc. | 3.9 | n.s. | $2.08 | (E) Nasdaq |  |
| 01-27 | MTH | Meritage Homes Corporation | 3.8 | n.s. | $0.93 | (E) Nasdaq |  |
| 01-27 | EXTR | Extreme Networks, Inc. | 3.7 | n.s. | $0.20 | (E) Nasdaq |  |
| 01-27 | SLG | SL Green Realty Corp | 3.4 | n.s. | $2.37 | (E) Nasdaq |  |
| 01-27 | SMG | Scotts Miracle-Gro Company (The) | 3.1 | n.s. | $1 | (E) Nasdaq |  |
| 01-27 | MHO | M/I Homes, Inc. | 3.0 | BMO | $2.50 | (E) Nasdaq |  |
| 01-27 | HWKN | Hawkins, Inc. | 3.0 | n.s. | $0.72 | (E) Nasdaq |  |
| 01-27 | FIBK | First Interstate BancSystem, Inc. | 2.9 | n.s. | $0.70 | (E) Nasdaq |  |
| 01-27 | FFBC | First Financial Bancorp. | 2.8 | n.s. | $0.85 | (E) Nasdaq |  |
| 01-27 | LPL | LG Display Co., Ltd. | 2.6 | n.s. | $0.11 | (E) Nasdaq |  |
| 01-27 | TOWN | Towne Bank | 2.4 | n.s. | $0.77 | (E) Nasdaq |  |
| 01-27 | BBT | Beacon Financial Corporation | 2.3 | n.s. | $0.78 | (E) Nasdaq |  |
| 01-27 | TOP | TOP Financial Group Limited | 2.1 | n.s. | - | (E) Nasdaq |  |
| 01-27 | MBIN | Merchants Bancorp | 2.0 | n.s. | $1.41 | (E) Nasdaq |  |
| 01-28 | PG | Procter & Gamble Company (The) | 400.3 | n.s. | $1.81 | (E) Nasdaq |  |
| 01-28 | GE | GE Aerospace | 349.7 | n.s. | $2.03 | (E) Nasdaq | FMP 01-21 vs Nasdaq 01-28: **conflict, unresolved**; W1 shortlist (not queued) |
| 01-28 | INTC | Intel Corporation | 275.6 | n.s. | $0.15 | (E) Nasdaq + FMP agree | **A-queue** |
| 01-28 | ABT | Abbott Laboratories | 179.6 | n.s. | $1.64 | (E) Nasdaq |  |
| 01-28 | TMUS | T-Mobile US, Inc. | 167.0 | AMC | $2.71 | (E) Nasdaq |  |
| 01-28 | ISRG | Intuitive Surgical, Inc. | 142.2 | n.s. | $2.47 | (E) Nasdaq |  |
| 01-28 | COF | Capital One Financial Corporation | 101.1 | n.s. | $4.95 | (E) Nasdaq |  |
| 01-28 | VLO | Valero Energy Corporation | 92.3 | BMO | $19.32 | (E) Nasdaq |  |
| 01-28 | CSX | CSX Corporation | 88.2 | n.s. | $0.53 | (E) Nasdaq |  |
| 01-28 | FCX | Freeport-McMoran, Inc. | 70.0 | n.s. | $0.89 | (E) Nasdaq |  |
| 01-28 | NOK | Nokia Corporation | 43.0 | BMO | $0.17 | (E) Nasdaq + FMP agree |  |
| 01-28 | NTRS | Northern Trust Corporation | 27.6 | n.s. | $3.08 | (E) Nasdaq |  |
| 01-28 | HBAN | Huntington Bancshares Incorporated | 25.9 | n.s. | $0.40 | (E) Nasdaq |  |
| 01-28 | DOV | Dover Corporation | 25.4 | BMO | $2.80 | (E) Nasdaq |  |
| 01-28 | PHM | PulteGroup, Inc. | 22.1 | BMO | $2.47 | (E) Nasdaq |  |
| 01-28 | EWBC | East West Bancorp, Inc. | 15.1 | n.s. | $2.80 | (E) Nasdaq |  |
| 01-28 | MKC | McCormick & Company, Incorporated | 13.1 | n.s. | $0.77 | (E) Nasdaq |  |
| 01-28 | MKC.V | McCormick & Company, Incorporated | 13.1 | n.s. | - | (E) Nasdaq |  |
| 01-28 | AA | Alcoa Corporation | 9.1 | n.s. | $1.52 | (E) Nasdaq |  |
| 01-28 | ORI | Old Republic International Corporation | 9.1 | n.s. | $0.73 | (E) Nasdaq |  |
| 01-28 | SSB | SouthState Bank Corporation | 8.4 | n.s. | $2.42 | (E) Nasdaq |  |
| 01-28 | COLB | Columbia Banking System, Inc. | 7.0 | n.s. | $0.80 | (E) Nasdaq |  |
| 01-28 | CBSH | Commerce Bancshares, Inc. | 6.8 | n.s. | $1.03 | (E) Nasdaq |  |
| 01-28 | UBSI | United Bankshares, Inc. | 5.5 | n.s. | $0.97 | (E) Nasdaq |  |
| 01-28 | GBCI | Glacier Bancorp, Inc. | 5.2 | n.s. | $0.84 | (E) Nasdaq |  |
| 01-28 | ASB | Associated Banc-Corp | 4.7 | n.s. | $0.80 | (E) Nasdaq |  |
| 01-28 | AUB | Atlantic Union Bankshares Corporation | 4.5 | n.s. | $0.98 | (E) Nasdaq |  |
| 01-28 | ALK | Alaska Air Group, Inc. | 4.3 | n.s. | ($2.05) | (E) Nasdaq |  |
| 01-28 | EBC | Eastern Bankshares, Inc. | 4.2 | n.s. | $0.51 | (E) Nasdaq |  |
| 01-28 | MBLY | Mobileye Global Inc. | 4.0 | n.s. | ($0.02) | (E) Nasdaq |  |
| 01-28 | FFIN | First Financial Bankshares, Inc. | 3.7 | n.s. | $0.53 | (E) Nasdaq |  |
| 01-28 | CATY | Cathay General Bancorp | 3.6 | n.s. | $1.50 | (E) Nasdaq |  |
| 01-28 | BANF | BancFirst Corporation | 3.6 | n.s. | $1.97 | (E) Nasdaq |  |
| 01-28 | INDB | Independent Bank Corp. | 3.3 | n.s. | $1.98 | (E) Nasdaq |  |
| 01-28 | CNS | Cohen & Steers Inc | 3.3 | n.s. | $0.82 | (E) Nasdaq |  |
| 01-28 | NG | NovaGold Corp | 2.8 | n.s. | $0.08 | (E) Nasdaq |  |
| 01-28 | SLM | SLM Corporation | 2.7 | n.s. | $0.35 | (E) Nasdaq |  |
| 01-28 | CUBI | Customers Bancorp, Inc | 2.3 | n.s. | $2.28 | (E) Nasdaq |  |
| 01-29 | XOM | ExxonMobil Holdings Corporation | 616.9 | n.s. | $4.19 | (E) Nasdaq + FMP agree | **A-queue** |
| 01-29 | CVX | Chevron Corporation | 387.0 | n.s. | $5.80 | (E) Nasdaq + FMP agree | **A-queue** |
| 01-29 | AXP | American Express Company | 201.2 | n.s. | $4.31 | (E) Nasdaq |  |
| 01-29 | VZ | Verizon Communications Inc. | 201.2 | n.s. | $1.15 | (E) Nasdaq + FMP agree |  |
| 01-29 | SMFG | Sumitomo Mitsui Financial Group Inc | 136.1 | n.s. | - | (E) Nasdaq |  |
| 01-29 | REGN | Regeneron Pharmaceuticals, Inc. | 107.0 | n.s. | $22.67 | (E) Nasdaq |  |
| 01-29 | CL | Colgate-Palmolive Company | 76.2 | n.s. | $0.98 | (E) Nasdaq |  |
| 01-29 | CNI | Canadian National Railway Company | 72.2 | n.s. | $1.56 | (E) Nasdaq |  |
| 01-29 | AON | Aon plc | 67.4 | n.s. | $4.70 | (E) Nasdaq |  |
| 01-29 | APD | Air Products and Chemicals, Inc. | 65.0 | n.s. | $3.44 | (E) Nasdaq |  |
| 01-29 | IMO | Imperial Oil Limited | 53.7 | n.s. | $4.12 | (E) Nasdaq |  |
| 01-29 | CHD | Church & Dwight Company, Inc. | 26.0 | n.s. | $1.01 | (E) Nasdaq |  |
| 01-29 | NMR | Nomura Holdings Inc ADR | 25.6 | n.s. | - | (E) Nasdaq |  |
| 01-29 | BEP | Brookfield Renewable Partners L.P. | 23.8 | n.s. | ($0.61) | (E) Nasdaq |  |
| 01-29 | CHTR | Charter Communications, Inc. | 20.0 | n.s. | $9.17 | (E) Nasdaq |  |
| 01-29 | SOFI | SoFi Technologies, Inc. | 16.2 | n.s. | $0.20 | (E) Nasdaq + FMP agree |  |
| 01-29 | BEN | Franklin Templeton, Inc. | 15.6 | n.s. | $0.74 | (E) Nasdaq |  |
| 01-29 | LYB | LyondellBasell Industries NV | 15.1 | n.s. | $1.51 | (E) Nasdaq |  |
| 01-29 | BSAC | Banco Santander Chile | 14.3 | n.s. | $0.69 | (E) Nasdaq |  |
| 01-29 | BEPC | Brookfield Renewable Corporation | 13.2 | n.s. | ($0.25) | (E) Nasdaq |  |
| 01-29 | MOG.A | Moog Inc. | 10.4 | n.s. | $2.88 | (E) Nasdaq |  |
| 01-29 | MOG.B | Moog Inc. | 10.4 | n.s. | - | (E) Nasdaq |  |
| 01-29 | ALV | Autoliv, Inc. | 8.5 | n.s. | $3.56 | (E) Nasdaq |  |
| 01-29 | IESC | IES Holdings, Inc. | 6.9 | n.s. | - | (E) Nasdaq |  |
| 01-29 | BBUC | Brookfield Business Corporation | 5.6 | n.s. | $1.59 | (E) Nasdaq |  |
| 01-29 | GNTX | Gentex Corporation | 4.0 | n.s. | $0.47 | (E) Nasdaq |  |
| 01-29 | FLG | Flagstar Bank, N.A. | 3.6 | n.s. | $0.03 | (E) Nasdaq |  |
| 01-29 | MCHB | Mechanics Bancorp | 2.8 | n.s. | $0.28 | (E) Nasdaq |  |
| 01-29 | WT | WisdomTree, Inc. | 2.8 | n.s. | $0.31 | (E) Nasdaq |  |
| 01-29 | ARCB | ArcBest Corporation | 2.7 | n.s. | $2.17 | (E) Nasdaq |  |
| 01-29 | FHB | First Hawaiian, Inc. | 2.6 | n.s. | $0.58 | (E) Nasdaq |  |

FMP-only rows inside the window (not in the Nasdaq ≥ $2B pull): **TLRY 2027-01-07** (E, below $2B on Nasdaq), **V 2027-01-28** (E; alphascope (E) agrees "Mastercard MA 01-28" only, V not confirmed), **LMT 2027-01-26** (E). FMP-dated names whose Nasdaq date differs are listed in the cross-check above.

### 1A.2 — Earnings beyond the C window to the 6-month end (2027-01-30 → 2027-06-15)

From FMP (E) unless tagged; secondary (E) where FMP is silent. Shortlist/A-queue names in bold.

| Date | Names (FMP unless tagged) |
|---|---|
| 02-01 | **DIS**, **PLTR** |
| 02-02 | **AMD**, PFE, FDX (T), PYPL, FUBO (T) |
| 02-03 | **GOOGL**, **UBER**, SNAP, ABBV; **LLY (E, Theta/alphascope secondary; no FMP row)**; **QCOM (E, alphascope)** |
| 02-04 | **AMZN**, **AAPL** (FMP; alphascope (E) says 01-28 AMC: conflict, unresolved), SIRI, SONY, CARR, MGM, RBLX |
| 02-09 | F, HOOD, KO |
| 02-10 | **CSCO**, **SHOP**, PEP; **SNDK (E, alphascope)**; **ANET 02-10/02-11 (E, carried projection / Findeal)**; **COP 02-10 (E, carried projection)** |
| 02-11 | PINS, COIN, RIVN, ROKU; **AMAT (E, alphascope)** |
| 02-12 | **MRNA** |
| 02-18 | **WMT**; **AKAM (E, Findeal)** |
| 02-23 / 02-24 / 02-25 | LCID / **NVDA**, ZM / BIDU, ETSY, RKT; **NTAP 02-25 (E, Findeal)**; **CRM 02-24 (E, alphascope)** |
| 03-01 → 03-18 | RIOT 03-01, **TGT 03-02**, COST/BILI 03-04, NIO 03-09, **ADBE 03-11**, DOCU 03-16, BABA 03-18 |
| 04-30 | FUBO (T) |
| 05-01 → 06-15 | **no vendor rows** (coverage gap) |

**Projected-only (carried, (E), not re-verified this run):** SMCI 2027-02-02. **AVGO** FQ1 FY27 (quarter ends 2027-01-31 per the 12-09 release) and **ORCL** FQ3 FY27: early-to-mid March by pattern, INFERRED, **undated** (no vendor row, no issuer notice).

### Resolved since the last W1 (2026-12-07 → 2026-12-15)

Sessions all covered by D1 records (see header). MEASURED prices are IBKR regular-session closes.

| Date | Event | Outcome (primary source unless tagged) | Reaction |
|---|---|---|---|
| 12-07 | LLY TRIUMPH-5 (retatrutide vs Zepbound) | Superior weight loss, -25.7% vs -20.3% at 80 weeks; all key secondaries met (Lilly release 12-07) | LLY 1424.07 (12-04) → 1428.54 (12-07) |
| 12-07 | FSLR: Commerce/BIS Chapter 99 notice publication | Consumed; Section 232 polysilicon duty and minimum import prices in force since 12-04 (FSLR 10-Q) | FSLR 149.66 → 147.14; 138.19 by 12-15 (-7.7%) |
| 12-07 | COGT bezuclastinib NonAdvSM | FDA requires REMS with ETASU; company expects the **12-30 PDUFA to be extended** (Cogent release 12-07) | not measured |
| 12-09 | **FOMC** | +25 bp to **4.00-4.25%**, 12-0; SEP median end-2027 **4.6%** (two more hikes; 8 of 18 see three); statement dropped "accumulation of more information" (federalreserve.gov statement and Warsh opening statement 12-09) | SPY 724.36 (12-08) → 724.75 (12-09) |
| 12-09 | **AVGO** FQ4 FY26 | Revenue $35.44B (+97%) vs $34.88B; non-GAAP EPS $3.91 vs $3.81; AI semis $22.3B (+245%); **FQ1 guide $38.7B vs $37.2B**, AI $26.0B; FY27 AI outlook raised to **$125B** on the call (from $115B, not restated $230B for FY28); $20B buyback; dividend +11% (SEC 8-K Ex. 99.1; CNBC/Reuters for consensus and the call) | 316.37 → 322.66 (12-10) → 350.80 (12-11); 349.95 on 12-15 (+10.3% vs 12-04) |
| 12-09 | **ADBE** FQ4 FY26 | Revenue $6.87B (+11%), non-GAAP EPS $6.38; ARR $28.10B (+9.5%, **below its 10.2% target**); **FY27 revenue $27.90-28.10B vs ~$29.0B consensus**, ending ARR growth ~3%, Creativity flat (SEC 8-K Ex. 99.1; stockanalysis/Investing for consensus) | -5.66% in session pre-print (D1 `6f1bc18e`), about -6% after hours; 207.89 on 12-11 (ppc.land, secondary) |
| 12-09 | **NVDA** 10-Q (extension deadline) | Filed 12-09 4:41 pm ET; **no restatement**; disclosure controls not effective; material weaknesses stand; remediation incl. a Chief Compliance Officer; timing uncertain (SEC 10-Q `0001045810-26-000101`) | 132.82 (12-09) → 125.57 (12-10) → 119.22 (12-15), a 2026 low |
| 12-10 | November CPI | Headline -0.1% m/m, 3.7% y/y; core +0.2% m/m (BLS via secondary) | SPY -2.93% (724.75 → 703.50), with the Nscale data-centre pause (D1 `9ad46be3`) |
| 12-10 | COST Q1 FY27 | After close; outcome not read (not a shortlist name; D1 `7564f9c9` assigns it to the 12-11 screen) | — |
| 12-11 | **LLY** Foundayo (orforglipron) T2D approval | FDA approved the T2D indication (Lilly release 12-11). The obesity indication was approved 2026-04-01, 294 days before its 2027-01-20 PDUFA (FDA release), so **the 01-20 PDUFA listed by aggregators is moot** | 1374.86 (12-11) → 1347.48 (12-15) |
| 12-11 | **CORT** relacorilant PDUFA | **Extended 90 days to 2027-03-17** after label negotiations (Corcept release 12-11); was 12-17 | shares rose on the news (Fierce Pharma, secondary) |
| 12-11 | OpenAI (WSJ via Bloomberg/TechCrunch) | Enterprise product missed its Q4 target by 42%; corporate sales +1% m/m in November; GPT-6.3 Astra launched 12-11 (secondary; OpenAI is private) | — |
| 12-14 | **ORCL** FQ2 FY27 | Revenue $22.09B (+38%) vs guide +30-34%; OCI $10.0B (+146%); non-GAAP EPS $2.04 (incl. Ampere gain); **RPO $638B, down from $664B**; FCF -$24.4B on capex $30.8B; FY27 capex $90-95B reaffirmed; $42B new OCI contracts with Google, Meta and others (Oracle 8-K Ex. 99.1 via valueaddvc; D1 12-15) | **+9.86%** on 12-15 (98.60 → 108.32) |
| 12-15 | November PPI | Headline -0.1% m/m, core +0.4% vs +0.2% (D1 12-15) | SPY -1.27% |
| 12-15 | NVDA China | Halted shipments of export-compliant AI chips (Reuters via D1 12-15) | NVDA new 2026 low |
| 12-15 | G20 / tariff truce | Trump says the truce (expires 2027-01-10, relief ends 01-09 23:59 ET) will be extended; no signed terms; Beijing has not confirmed; Trump-Xi dinner the evening of 12-15, outcome not yet reported (CNBC, Latin Times, The Edge, secondary) | — |

### 1A.4 — Product launches, keynotes, developer events (2026-12-15 → 2027-06-15)

| Date | Event | Names | Status / source |
|---|---|---|---|
| 2027-01-04 | CES Unveiled Las Vegas | consumer tech | (C) ces.tech |
| 2027-01-06 → 01-09 | **CES 2027**; keynotes Qualcomm (Amon), Lenovo (Sphere), Waymo, WMG; NVIDIA showcase and CES Foundry 01-06 (NVIDIA lists 01-05 → 01-09) | QCOM, NVDA, GOOGL (Waymo), consumer HW | (C) ces.tech; nvidia.com |
| 2027-01-11 → 01-14 | **J.P. Morgan Healthcare Conference** (45th) | LLY, VRTX, MRK, MRNA and biopharma | (C) jpmorgan.com |
| 2027-01-18 → 01-22 | World Economic Forum, Davos | macro/policy | (E) Vendelux, EventAfter |
| 2027-03-14 → 03-18 | **NVIDIA GTC 2027**, San Jose | NVDA, AI supply chain | (C) nvidia.com/gtc FAQ |
| Q1 2027 (undated) | OpenAI follow-on to GPT-6.3 Astra; funding round reported cut to ~$20B at $1.25T (secondary) | ORCL, MSFT, AMD, AVGO, NVDA counterparties | (T) |

### 1A.5 — Analyst and investor days

| Date | Event | Status |
|---|---|---|
| 2027-03-16/17 | J.P. Morgan Industrials Conference (Washington) | (C) jpmorgan.com |
| 2027-03-01/03 | J.P. Morgan Global Leveraged Finance Conference | (C) jpmorgan.com |
| — | No company investor day for a shortlist name was found dated in the window (not searched name by name) | — |

### 1A.6 — Regulatory, legal, trade and macro

| Date | Item | Names | Status / source |
|---|---|---|---|
| 12-16 | November retail sales (Census), industrial production | macro | (C) agency calendars via secondary |
| 12-17 | **Senate Banking Committee hearing on US export controls** (Lutnick per D1) | NVDA, AMD | (E) chipdispatch 12-14; D1 12-15 |
| 12-17 / 12-18 | ECB (+25 bp ~99.8% priced) / BoJ (+25 bp ~99.6% priced) | macro | (E) Polymarket via Vantage 12-15 |
| 12-23 | Q3 GDP third estimate + November PCE (BEA, 8:30 ET) | macro | (C) BEA via fiscalhour |
| 12-30 | FOMC minutes (Dec 8-9), 2:00 pm ET | macro | (C) federalreserve.gov December calendar |
| 2027-01-05 | JOLTS (Nov) | macro | (C) BLS Jan-2027 schedule |
| **2027-01-08** | **Employment Situation (Dec)** | macro | **(C) BLS** |
| **2027-01-09 23:59 ET** | **US-China tariff truce relief ends** (USTR notices); extension pledged, unsigned | NVDA, AMD, AAPL, soybeans | (C) USTR via newsmerica; (E) status |
| **2027-01-13** | **CPI (Dec)** | macro | **(C) BLS** |
| 2027-01-14 / 01-15 | PPI (Dec) / retail sales (Dec) | macro | (C) BLS / Census |
| 2027-01-18 | MLK Day, market closed | — | `state.market_calendar` |
| **2027-01-26/27** | **FOMC** (decision 01-27 2:00 pm ET; tentative until confirmed; not marked as an SEP meeting) | macro | (C) federalreserve.gov via fiscalhour/mgiedit |
| 2027-01-28 | Q4 GDP advance + Dec PCE (BEA) | macro | (E) mgiedit; BEA has not posted 2027 dates |
| 2027-02-05 / 02-11 | Jobs (Jan) / CPI (Jan) | macro | (C) BLS |
| ≤ 2027-02-28 | **VRTX povetacicept PDUFA** (outer bound) | VRTX | (C) Vertex 11-25 |
| 2027-03-17 | CORT relacorilant PDUFA (extended) | CORT | (C) Corcept 12-11 |
| 2027-06-29 | COGT bezuclastinib AdvSM PDUFA (NonAdvSM 12-30 date expected to be extended, new date undisclosed) | COGT | (C-secondary) HCPLive 12-10 |
| ongoing | NVDA board investigation; SEC/DOJ/Commerce inquiries per the 10-Q (MLQ, secondary) | NVDA, SMCI | (T) undated |

### 1A.7 — Restructuring, M&A and structural

- **CRWD/Zscaler** all-stock deal: shareholder vote and approvals pending, close 2H FY28 (carried; undated).
- **MRVL/Lumentum** all-stock deal (carried; undated).
- **Adobe**: CEO transition (Chakravarthy CEO from 12-01); sales-org restructuring, $44M Q4 charge (8-K, via The Valuation Street).
- **JPM**: CFO Barnum to vice chair early 2027 (Goldman Sachs conference transcript 12-09).
- **Bank capital rule** finalised 12-10, GSIB CET1 requirement -4.1% from 2028-01-01 (Andra Markets, secondary).
- **NVDA**: proposed retention of ownership of complete systems supplied to regional clouds (Investing.com, secondary).
- **Nscale** paused a West Virginia data-centre build pending financing; ERCOT delayed 18 AI-related projects (Investing.com, secondary).

### 1A.8 — Universe rails (carried, dated)

Market-cap rail applied as ≥ $2B on the Nasdaq per-day file. The bulk market-cap/ADV universe cannot be enumerated on this FMP tier (standing, not re-alerted), so the A universe is the union of the Nasdaq file, FMP rows, the A-queue census and the carried shortlist.

### 1A.9 — Rows struck, rejected or corrected this cycle

- **LLY 2027-01-20 "Foundayo PDUFA"** (theraradar): struck. The FDA approved the obesity indication 2026-04-01; the date is the original goal date of an application already decided.
- **CORT 12-17**: moved to 2027-03-17 (C). **COGT 12-30**: expected to be extended (C), new date unknown, kept as (T).
- **NFLX 01-19 → 01-21** (C, Netflix IR). **GS** 01-19 (FMP/issuer) over Nasdaq 01-21; **JNJ** 01-26 over Nasdaq 01-20; **MS** 01-14 over Nasdaq 01-21.
- **Unresolved, left as conflicts:** GE 01-21/01-28, UNH 01-20/01-26 (alphascope (E) even says 01-12), GM 01-26/01-27, AAPL 01-28 (alphascope) vs 02-04 (FMP), INTC 01-28 (FMP + Nasdaq) vs 01-21 (Theta), GOOGL 02-03 (FMP) vs 02-02 (analystbro), META/TSLA 01-27 (FMP + Nasdaq) vs 02-03 (analystbro). Vendor projections; the FMP/Nasdaq agreement is used where it exists.
- **SPCX** (Nasdaq-only, 01-19): not carried.

### 1A.10 — Names with NO firm forward earnings date

AVGO, ORCL (both printed in the window; next prints early-to-mid March by pattern, INFERRED), FSLR, MRVL, SNOW, CRWD, CRM (02-24 alphascope (E) only), TTWO, NTAP (02-25 Findeal (E) only), OKTA, HPE, DELL, PANW, INTU, CEG, NBIS, ETN, DDOG, CAT, RDDT, HD, MRK. No date was fabricated.

### 1A.11 — Liquidity rail (30-day ADV ≥ $10M), carried

Every ranked A name is a large cap far above the rail (carried). Not re-measured this run.

## PART 1B — Strategy C universe, 45-day window (2026-12-15 → 2027-01-29)

### 1B.1 — FOMC

| Event | Date | Status / source |
|---|---|---|
| FOMC minutes (Dec 8-9 meeting) | 2026-12-30, 2:00 pm ET | (C) federalreserve.gov December calendar |
| **FOMC meeting** | **2027-01-26/27, decision 01-27 2:00 pm ET** | (C) federalreserve.gov FOMC calendar (tentative until the December meeting confirms it; secondary sources treat it as set) |
| Next after | 2027-03-17 (outside the window) | (E) DeFi Rate/Kalshi listing |

### 1B.2 — Earnings inside the C window: company-IR-confirmed subset

| Ticker | Date | Source |
|---|---|---|
| MU | 2026-12-17 AMC, call 2:30 pm MT | (C) Micron release 2026-11-19 |
| JPM | 2027-01-14, results ~6:45 am ET, call 8:30 am ET | (C) JPMorganChase IR events page and release 2025-05-21 |
| WFC | 2027-01-14, results ~7:00 am, call 10:00 am ET | (C-secondary) Wells Fargo newsroom via JorgAI |
| C | 2027-01-14, call 11:00 am ET | (C-secondary) Citi via JorgAI |
| BAC | 2027-01-15, results ~6:45 am ET | (C-secondary) BofA via JorgAI |
| USB | 2027-01-15 before the open, call noon | (C-secondary) USB release 11-24 via JorgAI |
| NFLX | 2027-01-21, earnings interview 1:45 pm PT | (C) Netflix IR event page |
| NKE | 2026-12-17 after the close | (E) Nasdaq + FMP; previews (Admirals 12-15) |
| CCL | 2026-12-18 BMO | (E) Nasdaq + FMP |

All other C-window earnings rows are in 1A.1 as (E).

### 1B.3 — FDA PDUFA dates in window (2026-12-15 → 2027-01-29)

| Date | Sponsor | Drug / indication | Status / source |
|---|---|---|---|
| ~~12-17~~ | CORT | relacorilant, hypercortisolism | **Extended to 2027-03-17** (C, Corcept 12-11): out of window |
| 12-18 | Camurus (CAMX.ST/CAMRF) | CAM2029, acromegaly (resubmission) | (E) CatalystAlert, pdufa.bio; not US-listed common |
| 12-18 | Ono | tirabrutinib, PCNSL | (E) HealthcareQuant; not US-listed |
| 12-19 (Sat) | Hansa (HNSA) | imlifidase, kidney transplant desensitisation | (C-secondary) Hansa release via BioPharmSignal; not US-listed |
| **12-22** | **MLYS** | lorundrostat, hypertension | (C-secondary) Mineralys 8-K/IR via readouts/BioPharmSignal; options-implied ±39% (BioRadar, E) |
| **12-23** | **GILD** (Arcellx) | anito-cel, 4L+ RRMM | (C-secondary) Gilead release via BioPharmSignal |
| 12-27 (Sun) | **PRAX** | relutrigine, SCN2A/SCN8A DEE (extended from 09-27) | (C-secondary) Praxis release |
| 12-27 (Sun) | VTRS | MR-107A-02 (fast-acting meloxicam) | (C-secondary) Viatris 05-18 / SEC |
| ~~12-30~~ | COGT | bezuclastinib NonAdvSM | **Extension expected, new date undisclosed** (C, Cogent 12-07): (T) |
| 12-31 | NVO | CagriSema, obesity | (E) BioPharmSignal only; not verified |
| 01-02 | NTLA | (priority review) | (E) CatalystAlert "AI-detected" |
| 01-03 (Sun) | ARGX | efgartigimod, gMG (priority) | (E) CatalystAlert, SEC-cited |
| 01-06 | IBRX | Anktiva + BCG, papillary NMIBC | (E) theraradar |
| 01-10 (Sun) | RHHBY | Enspryng, MOGAD | (E) pdufa.bio (BiopharmaWatch says "January") |
| 01-18 | ETON / HRMY | ET-105 rGERD / HBS-102 narcolepsy | (E) CatalystAlert "AI-detected" |
| ~~01-20~~ | LLY | orforglipron obesity | **Struck: approved 2026-04-01** (FDA) |
| **01-21** | **DYN** | z-rostudirsen, DMD exon 51 (priority, accelerated) | (C-secondary) Dyne Ex. 99.1 via readouts; implied ±70% (BioRadar, E) |
| **01-28** | **INSM** | Arikayce full approval, MAC (sNDA) | (C-secondary) Insmed Ex. 99.1 |
| **01-29** | **PRAX** | ulixacaltamide, essential tremor (no AdCom planned) | (C-secondary) Praxis release; implied ±37% (BioRadar, E) |
| 01-30 / 02-01 | PHAR / AGIO | Joenja (sNDA) / mitapivat SCD (sNDA) | outside the window |

### Macro calendar in C window (2026-12-15 → 2027-01-29)

See 1A.6. Router-relevant: **FOMC 01-27**; the inputs ahead of it are Nov PCE (12-23), FOMC minutes (12-30), Dec jobs (01-08), Dec CPI (01-13) and Dec PPI (01-14). Market pricing for a 25 bp January hike: CME FedWatch ~76% after the Nov CPI (Cambridge, 12-10), 77% after the press conference (TheStreet, 12-09); Kalshi 77.5% at 12:00 UTC 12-15 (Vantage) and 79% at 5:16 pm ET 12-15 (DeFi Rate), all secondary (E). Hold ~19-21.5%.

## PART 2A — Strategy A ranked shortlist (2026-W51)

### The A-queue census — the PINNED query, run verbatim

`SELECT * FROM state.open_queue WHERE strategy = 'A'` → **47 rows** (MEASURED this run, 2026-12-16 ~04:18Z; delta 0 vs the 47 of W49; all `WATCHLIST` / `Strategy A queue` / `pending`, no `due_date`): AAPL, ADBE, AKAM, AMAT, AMD, AMZN, ANET, AVGO, CAT, CEG, COP, CRM, CRWD, CSCO, CVX, DDOG, DELL, FSLR, GEV, GOOGL, HD, HPE, IBM, INTC, INTU, JPM, LLY, META, MRK, MRVL, MSFT, MU, NBIS, NOW, NTAP, NVDA, OKTA, ORCL, PANW, QCOM, SMCI, SNOW, TGT, TTWO, VRTX, WMT, XOM. The hand count of that list is 47, matching the query; the query wins in any case. Every "QUEUED" / "NEW" mark below is tested against this list. **Reconciliation:** the ranked set is the same 50 admissible names as W49 (40 QUEUED, 10 NEW: ETN, LRCX, PLTR, UBER, SHOP, DIS, MRNA, GE, SNDK, RDDT) plus the same 8 DIRECTION-INADMISSIBLE names (4 QUEUED: ADBE, HD, WMT, AKAM; 4 not queued: DAL, CCL, UAL, AAL). Three census members are not ranked: IBM, MRK, NOW (no evidence read; IBM and NOW now carry a vendor date of 01-27 (E)). Net: **58 carried = 50 ranked admissible + 8 inadmissible; 44 of the 58 are on the census and 14 are not.**

Open positions (MEASURED, `state.current_positions`): **no A and no C position.** B: ALB, ANDE, ARQT (exit pending), AZO, CYTK, DDOG, ECG, EXPE, IRTC (exit pending), MCY, MTRN, NRIX (exit pending), ROK, RVMD, SM. D: AMZN (2 lots), DIS (2), GEV, GOOGL (2), ISRG, RTX, TSM (2), UBER. **DDOG is an open Strategy B position and is on the A queue: A and B may not hold the same name (`strategy/03_strategy_a.md`), so DDOG cannot convert while the B lot is open.** Strategy A NAV is $0 (`analytics.strategy_nav`).

### STEP 1 — the GATE DATE, re-derived from scratch, with the arithmetic shown

**DERIVED GATE DATE = 2026-12-15** (Rev 52 STEP 1, earliest of (a), (b), (c)).

**Router state read first.** A's `STRATEGY_ACTIVATION` reads **DO-NOT-ACTIVATE** (`state.current_regime`, as of 2026-11-04), so CATALYST-GATE MODE is live, not inert. A is LONG-ONLY. C reads HYBRID ACTIVATE (FOMC-only); B, D, E read DO-NOT-ACTIVATE (as of 12-10). Technical signals 12-15: VIX_REGIME HIGH, EQUITY_BREADTH WEAK, SPY_TREND NEUTRAL. Fundamental axes 12-07: stable growth, reaccelerating inflation, hawkish policy, neutral risk, latent shock.

- **(a) Next scheduled M1a/M1b re-score.** The pinned query returns `m1a` = **1**, `m1b` = **1** for December (`ops.run_log`, both run_date 2026-12-06). With `m1b ≥ 1`, (a) = next month's first trading day per `state.market_calendar` = **2027-01-04**.
- **(b) Open `PENDING_REGIME_REFRESH` `regime-refresh` items:** **`regime-refresh-20261215`, due_date 2026-12-15** (D2a, 22:48:53Z; payload triggers `breadth_mom_drop_gt10` and `vix_regime_high`, `trigger_run_start` 2026-12-10; resolving venue M1R). M1R ran at 13:07Z on 12-15, before the item existed; its next fire (12-16) is the drain.
- **(c) REFRESH REQUEST (D2a Step 0, verbatim query)** returned **1 row**: `vix_regime_high`, `trigger_run_start` 2026-12-15, logged 2026-12-15 23:19:33Z (D2 router review `c3dd7920`, NO-CHANGE). (b) found an open item, so **(c) does not apply**; it would also have resolved to D2a's next run (2026-12-16) and could not move the gate earlier than (b).
- **GATE DATE = earliest(2027-01-04, 2026-12-15, n/a) = 2026-12-15.** Delta vs W49 (gate 2026-12-06): the scheduled December re-score completed on 12-06/07, so (a) moved out to 2027-01-04, but an out-of-cycle refresh opened on 12-15 holds the gate at today. No input was unavailable. **Consequence: the gate is today, so no forward-dated catalyst can fall strictly before it: SPENT-BY-GATE = 0 and every candidate is GATE-SURVIVING with full (a)-(e).** **STEP 4 note:** when M1R drains `regime-refresh-20261215` (expected 12-16), the gate reverts to (a) = 2027-01-04 unless another refresh opens; at that gate MU (12-17) and JPM (01-14) would read SPENT-BY-GATE while VRTX (≤ 02-28) and the late-January/February prints would survive. That is next cycle's re-derivation, not this one's mark.

### STEP 2 — the DIRECTION ADMISSIBILITY rail (run before ranking and before gate classification)

Evidence: D1 records 12-06 → 12-15 (ids in the header), IBKR regular-session daily bars through 2026-12-15, and 14 Parallel web_search calls this run (issuer releases, SEC filings, FOMC statement/transcript, wire and secondary coverage).

- **Eight names stay DIRECTION-INADMISSIBLE** (ADBE, HD, WMT, AKAM, DAL, CCL, UAL, AAL). None is reversed and none enters the top-10. **ADBE's bearish thesis was supported by its own 12-09 document:** FY27 revenue guide about $1B below consensus, ending-ARR growth ~3%, Creativity flat, FY26 ARR below its 10.2% target.
- **NVDA stays DIRECTION UNRESOLVED.** The 10-Q (filed 12-09) carries no restatement, but the material weaknesses, the board investigation and the SEC/DOJ/Commerce inquiries remain open, and Nvidia halted its China-compliant shipments on 12-15. The demand evidence (Q3 revenue $115.8B, Q4 guide $130.0B) is not refuted, but a pre-catalyst long cannot size an open-ended governance and export-control event. Ineligible for the top-10.
- **TGT and AMAT stay DIRECTION UNRESOLVED** (no new evidence read). Ineligible for the top-10.
- **No new bearish names added.** The 12-10 and 12-14 selloffs were a rates-plus-AI-financing beta move (SPY -5.4% from 12-04 to 12-15); applying "everything fell" as bearish would be a category error for a long-only rail.

### STEP 3 — classification and counts

Gate date **2026-12-15**. SPENT-BY-GATE iff the dated forward catalyst is strictly before 2026-12-15.

**58 carried: 50 ranked admissible (NVDA, TGT, AMAT direction-unresolved, so 47 top-10-eligible) + 8 DIRECTION-INADMISSIBLE. 0 SPENT-BY-GATE, 58 GATE-SURVIVING.**

- **Catalysts consumed since W49 (MEASURED, minimum check):** AVGO 12-09, ADBE 12-09, NVDA 10-Q 12-09, ORCL 12-14, FSLR notice 12-07, FOMC 12-09, LLY retatrutide 12-07 and Foundayo T2D approval 12-11. Each is re-dated to its next item below.
- **Date moves vs W49 (delta):** AVGO 12-09 → **undated** (FQ1 early March INFERRED); ORCL 12-14 → **undated**; FSLR 12-07 → **undated**; NVDA 12-09 → **2026-12-17 (T, Senate export-control hearing)**, next print 02-24 (E); LLY undated → **2027-02-03 (E, secondary)**; GEV, LRCX, NOW, IBM undated → **2027-01-27 (E, Nasdaq)**; ANET 02-10 (E); AAPL 02-04 (FMP) with an 01-28 conflict; JPM 01-14 now **(C)**.
- **Nearest dated items after the gate:** Senate export-control hearing 12-17; MU and NKE 12-17; CCL 12-18; FOMC minutes 12-30; tariff truce lapse 01-09/10; jobs 01-08; CPI 01-13; JPM 01-14; MSFT/META/GEV/LRCX/NOW/IBM 01-27; FOMC 01-27. Dead zone of confirmed earnings 12-19 → 01-06 (standing plan-tier constraint, not re-alerted).
- **Dropped / new intake:** none.
- **Undated survivors (fail-open): 21** (AVGO, ORCL, FSLR, MRVL, SNOW, CRWD, CRM, TTWO, NTAP, OKTA, HPE, DELL, PANW, INTU, CEG, NBIS, ETN, DDOG, CAT, RDDT, HD). No date was fabricated.

### Week narrative (MEASURED facts with sources; inferences labelled)

Window 2026-12-07 → 2026-12-15 (W50 had no W1 run, so this section spans both weeks since W49).

- **MEASURED. Tape.** IBKR SPY 728.08 (12-04) → 724.75 (12-09) → **703.50 (12-10, -2.93%)** → 705.29 → 697.43 (12-14) → **688.57 (12-15)**: **-5.4%** since W49, below the 11-20 low close (689.81) on 12-15. D1 12-15: SPX 6,893.76 (-1.30%), VIX 25.40 (HIGH), Brent 83.32 (near four-month lows), $S5TH breadth 43.73, dollar index ~106.75 (21-month high). 10-year ~4.86-4.96% (TheStreet 12-09, TradingKey 12-15, secondary).
- **MEASURED. The Fed turned the path hawkish.** +25 bp to 4.00-4.25% (12-0); the SEP median for end-2027 rose to **4.6% from 4.1%**, two more hikes, with 8 of 18 at three and one official at cuts; total PCE 3.7% in 2026 falling to 2.4% in 2027; the statement dropped the "accumulation of more information" line; Warsh gave no forward guidance and said he anticipates "a different practice" for the dot plot in the new year (federalreserve.gov statement and transcript). January hike pricing ~76-79% (E). November CPI -0.1% m/m headline (3.7% y/y), November PPI core +0.4% (D1).
- **MEASURED. AI financing is the dominant factor.** WSJ (12-11, via Bloomberg/TechCrunch): OpenAI's enterprise product missed its Q4 target by 42%, corporate sales +1% m/m in November; OpenAI's raise was reported cut to ~$20B at $1.25T (The Inference, secondary). Nscale paused a West Virginia data centre pending financing and ERCOT delayed 18 AI projects (Investing.com, secondary). On 12-10 the Nasdaq fell about 3% and SOX nearly 4% (Univest, secondary; D1 `9ad46be3` XLK -4.15%). INFERRED: the market now separates AI names by funding exposure, not by their own prints; AVGO (+10.3%) and ORCL (+11.1%) rose on documents while NVDA (-14.1%), AMD (-7.8%), GOOGL (-8.0%) and MSFT (-6.2%) fell.
- **MEASURED. Banks entered a bear market.** KBW Bank Index 150.98 on 12-11, 22.1% below its August peak (FinanceFeeds, secondary). JPM 317.85 → 290.41 (-8.6%, IBKR): at the Goldman conference (12-09) CFO Barnum kept 2027 NII ex-Markets at ~$107B and guided Q4 IB fees up low teens, but raised 2027 expenses to **$116-117B from ~$114B** (transcript via stockanalysis). Dimon (12-11): JPM has "walked away from a lot of data center deals" (TIKR, secondary).
- **MEASURED. Prints and filings** are in the "Resolved" table (AVGO, ADBE, NVDA 10-Q, ORCL; LLY, CORT, COGT regulatory).
- **MEASURED. Trade.** The US-China truce lapses 01-09 23:59 ET; Trump says it will be extended ("We'll extend it, yeah, we'll do better"), Beijing has not confirmed, no terms have been published; USTR Greer said controls will be ratcheted up "if you have to" (CNBC, Latin Times, Chip Dispatch, secondary).
- **INFERRED.** The 12-04 W49 gap list mostly widened for the AI-capex and money-centre names (GOOGL, MSFT, AMD, JPM, NVDA) and closed for AVGO and ORCL, whose own documents beat. A widening is not a thesis: the rates leg (two more hikes priced) and the funding leg (OpenAI) are both live, and A is DO-NOT-ACTIVATE.
- **Gaps stated, not filled.** No 10-Q/10-K was read for any top-10 name except via issuer releases; COST, CIEN, LULU and other non-shortlist prints were not read; the Trump-Xi dinner outcome (evening of 12-15) was not yet reported; IBKR priced 13 shortlist names plus SPY and NKE only.

### Price context (IBKR regular-session daily bars via `get_price_history`, MEASURED)

13 shortlist names plus SPY priced (closes on 2026-12-04 and 2026-12-15). Unpriced names carry no price claim below.

| Ticker | 12-04 | 12-15 | Change | Note |
|---|---|---|---|---|
| SPY | 728.08 | 688.57 | -5.4% | 12-10 -2.93% |
| AVGO | 317.18 | 349.95 | +10.3% | 12-11 350.80 after the print |
| MU | 727.08 | 743.26 | +2.2% | range 665.15 (12-08) → 756.75 (12-11) |
| FSLR | 149.66 | 138.19 | -7.7% | |
| VRTX | 547.34 | 519.85 | -5.0% | |
| ORCL | 97.52 | 108.32 | +11.1% | 12-15 +9.86% on FQ2 |
| AMD | 451.14 | 415.79 | -7.8% | |
| GOOGL | 285.39 | 262.57 | -8.0% | |
| MSFT | 450.00 | 422.28 | -6.2% | |
| AMZN | 254.52 | 250.87 | -1.4% | |
| JPM | 317.85 | 290.41 | -8.6% | 12-14 -2.9% |
| NVDA | 138.81 | 119.22 | -14.1% | 2026 low |
| LLY | 1424.07 | 1347.48 | -5.4% | |

No IBKR call errored this run.

### TOP-10 — the actionable tier

**Selection rule (stated for W4).** Only ADMISSIBLE (long), GATE-SURVIVING names with a DATED post-gate catalyst ((C), (E) or (T) dated item); direction-unresolved names (NVDA, TGT, AMAT) are excluded. All ten rows are long and all ten are QUEUED; none is NEW. Rank reflects conviction in a mispricing against issuer documents, not momentum. **AVGO, ORCL and FSLR consumed their catalysts and are undated, so they move to 11-20.** **Risk statement for D2:** A is DO-NOT-ACTIVATE; VIX is HIGH; the Fed has priced two more hikes; OpenAI's revenue shortfall is the live counterparty risk for the AI names; banks are in a bear market. Sizing is D2's job, not this ranking's.

**1. MU - Micron.** (a) Bullish. (b) Micron's own notice (2026-11-19, https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/): FQ1 results Thursday **2026-12-17**, call 2:30 pm MT. Guide (09-30 release): revenue $61.5B ± $1.5B, non-GAAP EPS $38.15 ± $1.00, gross margin ~86.25%; management called FQ1 gross margin the floor for FY27 (biggo, secondary). Consensus $38.28 EPS / $62.04B (Earnings Whispers via Admirals 12-14, E); whisper $39.86. CHIPS Act buyback restriction expires with the print, $35.16B authorisation (biggo, E). Price 727.08 → 743.26 (+2.2%) after an 8-session range of 665-757. Counter-evidence: Bernstein downgrade 12-07 citing a DRAM/NAND price peak within 6-12 months; 128Gb MLC NAND contract prices -8% in November, the first drop in 23 months (Chip Dispatch, E); memory is capex-geared and exposed to the OpenAI/neocloud funding channel. Options price ~9.3% (MEASURED, see PART 2C). (c) FQ1 **2026-12-17 (C)** after the close. (d) QUEUED; no open position. (e) Top-10, conviction **3**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2026-12-17)

**2. VRTX - Vertex Pharmaceuticals.** (a) Bullish. (b) Vertex release 2026-11-25 (https://news.vrtx.com/news-releases/news-release-details/vertex-announces-extension-pdufa-target-action-date-three-months): povetacicept BLA (IgAN) action date **no later than 2027-02-28** after a major amendment. NEJM interim (published 2026-11-05, https://www.nejm.org/doi/full/10.1056/NEJMoa2608682): UPCR -52.0% vs -4.3% at week 36 (difference -49.8 points), Gd-IgA1 -77.4% vs +9.1%, hematuria resolution 85% vs 23%; adverse events 75% vs 78%, serious 3% vs 4%. Price 547.34 → 519.85 (-5.0%) with no company news found (INFERRED: rates/beta). Counter-evidence: the FDA's question is undisclosed; a second extension or a CRL is possible; approved competitors. JPM Healthcare (01-11 → 01-14) is a possible update venue (INFERRED). (c) PDUFA no later than **2027-02-28 (C)**. (d) QUEUED (queue row still cites the superseded 11-30 PDUFA; overwrite). No open position. (e) Top-10, conviction **2-3** (the efficacy document is primary and peer-reviewed). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-28)

**3. JPM - JPMorganChase.** (a) Bullish. (b) Goldman Sachs conference transcript 12-09 (https://stockanalysis.com/stocks/jpm/transcripts/799364-goldman-sachs-2026-u-s-financial-services-conference/): 2027 NII ex-Markets ~$107B "nothing's changed"; Q4 IB fees up low teens; M&A pipeline "quite healthy... into 2027"; 2027 expenses **$116-117B** vs ~$114B before. Final GSIB capital rule 12-10 cuts CET1 requirements 4.1% from 2028 (Andra Markets, E). Price 317.85 → 290.41 (-8.6%), lowest close since late March, in a sector bear market (KBW -22.1% from peak). Gap hypothesis (INFERRED): the market is pricing peak earnings and credit loss on a hawkish Fed while the issuer's revenue guide is unchanged and capital rules eased; the 01-14 print brings full 2027 guidance. Counter-evidence: the expense raise is real and lands on EPS; buybacks fell to ~$1B in Q3 (Investing.com, E); payrolls -6k and a hiking Fed raise credit costs; AI-adjacent lending exposure (~$29B in the property category including data centres, TIKR, E). (c) Q4 **2027-01-14 (C)**, results ~6:45 am ET. (d) QUEUED; no open position. (e) Top-10, conviction **2** (up from 1: the dated print now has an issuer-sourced gap). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-14)

**4. GOOGL - Alphabet.** (a) Bullish. (b) Oracle's 12-14 release names Google among the customers on $42B of new OCI contracts (Oracle Ex. 99.1 via valueaddvc), and the WSJ data (via AI Daily Insights, secondary) show enterprise spending moving from OpenAI to Anthropic, in which Alphabet holds a stake (carried). No Alphabet filing read this run. Price 285.39 → 262.57 (-8.0%), with -3.7% on 12-10 (Univest, E). Counter-evidence: capex intensity in a funding-scare tape; the Kuo TPU-cut report (carried); Waymo/CES 01-06 are side items. (c) Next print **2027-02-03 (E)** (FMP; analystbro (E) says 02-02). (d) QUEUED; **open Strategy D lots (2)** (A and D overlap is permitted; flag the same-name exposure). (e) Top-10, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-03)

**5. AMD - Advanced Micro Devices.** (a) Bullish. (b) Q4 guide ~$17B ± 3% (carried); FMP consensus revenue $17.08B / EPS $2.90 for 02-02. Price 451.14 → 415.79 (-7.8%; -6.8% on 12-10 per D1 `9ad46be3`). Counter-evidence: AMD's multiyear OpenAI chip deal is the most direct exposure to the 42% enterprise miss; MI325X China exports under case-by-case review (Chip Dispatch, E); the tariff truce is unsigned. (c) Next print **2027-02-02 (E)** (FMP). (d) QUEUED; no open position. (e) Top-10, conviction **2** (low end). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-02)

**6. MSFT - Microsoft.** (a) Bullish. (b) No Microsoft filing read this run. Price 450.00 → 422.28 (-6.2%), D1 12-09 -3.5% on the software selloff. Gap hypothesis (INFERRED): Azure demand is diversified across model vendors, and Oracle's 12-14 print shows OCI demand still accelerating (+146%), which is evidence for cloud demand, not against it. Counter-evidence, load-bearing: Microsoft is OpenAI's largest partner, and the WSJ's 42% enterprise miss bears directly on Azure OpenAI consumption and the equity-method line; seat-based software is being de-rated (ADBE FY27 guide). (c) FQ2 **2027-01-27 (E)** (FMP + Nasdaq; Theta (E) after the close). (d) QUEUED; no open position. (e) Top-10, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-27)

**7. LLY - Eli Lilly.** (a) Bullish. (b) Two issuer documents in the window: TRIUMPH-5 (12-07, https://investor.lilly.com/news-releases/news-release-details/lillys-retatrutide-first-therapy-deliver-superior-weight-loss-vs): retatrutide -25.7% vs Zepbound -20.3% at 80 weeks, 50.0% vs 32.7% below BMI 30; and the **FDA approval of Foundayo for T2D (12-11, https://investor.lilly.com/news-releases/news-release-details/fda-approves-lillys-foundayo-orforglipron-once-daily-glp-1-pill)**, with two of the three largest PBMs covering it. Price 1424.07 → 1347.48 (-5.4%) across both releases. Gap hypothesis (INFERRED): two positive regulatory/clinical documents in a week with the stock down. Counter-evidence: obesity pricing pressure; the move is in line with SPY (-5.4%), so the gap is relative, not absolute; NAION and GI label additions (Foundayo USPI 12/2026). (c) Next print **2027-02-03 (E, secondary: Theta, alphascope; no FMP row)**; JPM Healthcare 01-11 → 01-14 (C, venue). (d) QUEUED; no open position. (e) Top-10, conviction **2** (new to the tier; was rank 30 and undated). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-03)

**8. AMZN - Amazon.** (a) Bullish. (b) No new Amazon document read this run. Price 254.52 → 250.87 (-1.4%): the best relative performer of the AI-capex group (INFERRED: Anthropic's share gains versus OpenAI, carried). Counter-evidence: capex intensity; AI-financing contagion. (c) Q4 **2027-02-04 (E)** (FMP; Theta (E) after the close). (d) QUEUED; **open Strategy D lots (2)**. (e) Top-10, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-04)

**9. META - Meta Platforms.** (a) Bullish, reduced. (b) Oracle's 12-14 release names Meta among the new $42B OCI contract signers (via valueaddvc): evidence of continued capacity buying. No Meta filing read this run. Not IBKR-priced. Counter-evidence: capex floor and negative FCF (carried); AI-financing de-rating. (c) Q4 **2027-01-27 (E)** (FMP + Nasdaq; analystbro (E) says 02-03). (d) QUEUED; no open position. (e) Top-10 (slot fill), conviction **1-2** (from rank 37). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-27)

**10. GEV - GE Vernova.** (a) Bullish. (b) Gap hypothesis (INFERRED, thin): grid/gas-turbine demand is contracted backlog, while the market sold power names on the Nscale pause and the ERCOT audit delaying 18 AI projects (secondary). No GEV document read this run; not priced. Counter-evidence: data-centre power capex is exactly what the ERCOT and Nscale items put in question. (c) Q4 **2027-01-27 (E, Nasdaq only)**. (d) QUEUED; **open Strategy D lot**. (e) Top-10 (slot fill), conviction **1-2** (from rank 46). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-27)

### 11-20

**11. AVGO - Broadcom.** (a) Bullish. (b) FQ4 FY26 8-K Ex. 99.1 (12-09, https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm): revenue $35.44B (+97%), AI semis $22.3B (+245%), FQ1 guide $38.7B (+100%) with AI $26.0B, 66% operating margin held; FY27 AI outlook $125B on the call (CNBC/Reuters, E), the $230B FY28 figure not restated. Price 317.18 → 349.95 (+10.3%): the W49 gap largely closed. Counter: customer concentration in frontier labs (Hock Tan: demand from "frontier model customers" exceeds supply) is the same funding channel as OpenAI; the unrestated FY28 number. (c) Next print **undated** (early March INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **2** (catalyst consumed, gap narrower). GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**12. ORCL - Oracle.** (a) Bullish. (b) FQ2 FY27 (12-14, Oracle 8-K Ex. 99.1, https://sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm via valueaddvc): revenue $22.09B (+38%) above its +30-34% guide; OCI $10.0B (+146%); non-GAAP EPS $2.04 including an Ampere gain; **RPO $638B, down $26B q/q**; FCF -$24.4B on $30.8B capex; FY27 revenue ≥ $90B and EPS ≥ $8.10 reaffirmed. Price 97.52 → 108.32 (+11.1%). Counter: RPO fell for the first time and OpenAI is ~45% of the backlog (carried); interest expense +45%; capex funded by debt and equity. (c) Next print **undated** (March INFERRED). (d) QUEUED; no open position. Overwrite the 12-14 payload. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**13. FSLR - First Solar.** (a) Bullish (policy-protected US thin-film). (b) Section 232 polysilicon duty and minimum import prices in force since 12-04 (FSLR 10-Q, https://www.sec.gov/Archives/edgar/data/1274494/000127449426000212/fslr-20260930.htm: the company expects a favourable effect on future volume and pricing). The 12-07 Commerce notice is consumed. Price 149.66 → 138.19 (-7.7%). Counter: slowing orders (carried), customer deferrals, rates. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**14. NVDA - NVIDIA. DIRECTION UNRESOLVED.** (a) Direction unresolved. (b) 10-Q filed 12-09 (https://sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm): Q3 revenue $115.844B confirmed; no restatement; disclosure controls not effective; investigation also covers Ajay Puri's relationship with a former Super Micro sales leader and possible export-control violations; remediation timing "cannot estimate". 12-15: China shipments of compliant chips halted (Reuters via D1). Price 138.81 → 119.22 (-14.1%). Ineligible for the top-10. (c) **2026-12-17 (T)** Senate Banking export-control hearing; tariff truce 01-09; print **2027-02-24 (E, FMP)**. (d) QUEUED; no open position; overwrite the 12-09 (T) payload. (e) 11-20, conviction **1**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2026-12-17)

**15. MRVL - Marvell.** (a) Bullish. (b) FQ3 printed 12-01 (carried: revenue $3.155B +52%, FQ4 acceleration guided). Not priced; D1 12-09 notes MRVL among the hardware names that rose. (c) Next print **undated**. (d) QUEUED. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**16. SNOW - Snowflake.** (a) Bullish. (b) FQ3 printed 12-02 (carried: product revenue +45%, FY guide raised). Not priced. Counter: software de-rating (ADBE 12-09). (c) Next print **undated**. (d) QUEUED. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**17. CRWD - CrowdStrike.** (a) Bullish. (b) Q3 FY27 11-23 and the Zscaler deal (carried). D1 12-09: cyber names sold off (NET -7.0%, OKTA -6.7%). Not priced. (c) Next print / Zscaler vote **undated**. (d) QUEUED. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**18. TTWO - Take-Two.** (a) Bullish. (b) GTA VI launch record (carried); no post-launch company update found (not searched this run). (c) Next print **undated** (early February INFERRED). (d) QUEUED. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

**19. CRM - Salesforce.** (a) Bullish, reduced. (b) FQ3 12-02 (carried); ADBE's 12-09 guide (ARR ~3%) is adverse read-through for seat-based software (INFERRED). (c) Next print **2027-02-24 (E, alphascope only)**. (d) QUEUED. (e) 11-20, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-24)

**20. NTAP - NetApp.** (a) Bullish. (b) FQ2 12-01 with the FY27 guide raised (carried). (c) Next print **2027-02-25 (E, Findeal only)**. (d) QUEUED. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-25)

### 21-30

- **21. LRCX - Lam Research. NEW.** (a) Bullish. D1 `9ad46be3`: -7.3% on 12-10. Not priced. (c) **2027-01-27 (E, Nasdaq)**. (d) **NEW** (not on census). (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-27)
- **22. OKTA - Okta.** (a) Bullish, reduced. D1 12-09: -6.7%. (c) **undated**. (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **23. HPE - Hewlett Packard Enterprise.** (a) Bullish. Printed 11-23 (D1 carried). (c) **undated**. (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **24. DELL - Dell.** (a) Bullish. D1 `9ad46be3`: -7.0% on 12-10. (c) **undated**. (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **25. PANW - Palo Alto Networks.** (a) Bullish. (c) **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **26. ANET - Arista.** (a) Bullish. (c) **2027-02-10 (E, carried projection; Findeal (E) 02-11)**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-10)
- **27. INTU - Intuit.** (a) Bullish, reduced. (c) **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **28. CEG - Constellation Energy.** (a) Bullish. Data-centre power demand questioned by the ERCOT/Nscale items (secondary). (c) **undated**. (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **29. NBIS - Nebius.** (a) Bullish, reduced. -9.9% on 12-10 (Univest, E); neocloud funding is the open question. (c) **undated**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **30. ETN - Eaton. NEW.** (a) Bullish. (c) **undated**. (d) **NEW**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)

### 31-40

- **31. SMCI - Super Micro.** (a) Bullish. Named in Nvidia's 10-Q investigation context (former sales leader relationship). (c) **2027-02-02 (E, carried projection)**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-02)
- **32. QCOM - Qualcomm.** (a) Bullish, reduced. CES keynote 01-06 (C, Amon). (c) **2027-02-03 (E, alphascope)**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-03)
- **33. AAPL - Apple.** (a) Bullish. (c) **2027-02-04 (E, FMP; alphascope 01-28 conflict)**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-04)
- **34. DIS - Disney. NEW.** (a) Bullish. (c) **2027-02-01 (E, FMP)**. (d) **NEW**; two open D lots. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-01)
- **35. UBER - Uber. NEW.** (a) Bullish. (c) **2027-02-03 (E, FMP)**. (d) **NEW**; open D lot. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-03)
- **36. DDOG - Datadog.** (a) Bullish, reduced. **Open Strategy B position: A/B same-name exclusion applies.** D1 12-15: +6.27% with no own event. (c) **undated**. (d) QUEUED; **open B position**. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **37. CSCO - Cisco.** (a) Bullish. D1 12-07: -14.84% (reason not in the record excerpt read). (c) **2027-02-10 (E, FMP)**. (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-10)
- **38. SHOP - Shopify. NEW.** (a) Bullish. D1 12-11: +10.5%. (c) **2027-02-10 (E, FMP)**. (d) **NEW**. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-10)
- **39. GE - GE Aerospace. NEW.** (a) Bullish. (c) **2027-01-21 (E, FMP; Nasdaq 01-28 conflict, unresolved)**. (d) **NEW**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-21)
- **40. MRNA - Moderna. NEW.** (a) Bullish; vaccine-policy report carried as adverse. (c) **2027-02-12 (E, FMP)**. (d) **NEW**. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-12)

### 41-50

- **41. PLTR - Palantir. NEW.** (a) Bullish. (c) **2027-02-01 (E, FMP)**. (d) **NEW**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-01)
- **42. XOM - ExxonMobil.** (a) Bullish, weakened: Brent 83.32, near four-month lows (D1). (c) **2027-01-29 (E, FMP + Nasdaq)**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-29)
- **43. CVX - Chevron.** (a) Bullish, weakened (same Brent leg). (c) **2027-01-29 (E, FMP + Nasdaq)**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-29)
- **44. COP - ConocoPhillips.** (a) Bullish, weakened. (c) **2027-02-10 (E, carried projection)**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-10)
- **45. INTC - Intel.** (a) Bullish. D1 12-10 -7.6%. (c) **2027-01-28 (E, FMP + Nasdaq; Theta 01-21 conflict)**. (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-28)
- **46. CAT - Caterpillar.** (a) Bullish. (c) **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **47. SNDK - Sandisk. NEW.** (a) Bullish; NAND contract prices -8% in November is adverse (Chip Dispatch, E). (c) **2027-02-10 (E, alphascope)**. (d) **NEW**. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-10)
- **48. RDDT - Reddit. NEW.** (a) Bullish. (c) **undated**. (d) **NEW**. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **49. AMAT - Applied Materials. DIRECTION UNRESOLVED.** (a) Direction unresolved. D1 12-07: -9.41%. Ineligible for the top-10. (c) **2027-02-11 (E, alphascope)**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-11)
- **50. TGT - Target. DIRECTION UNRESOLVED.** (a) Direction unresolved (prior bearish thesis refuted 11-18; no replacement). Ineligible for the top-10. (c) **2027-03-02 (E, FMP)**. (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-03-02)

### DIRECTION-INADMISSIBLE tier

These belong to Strategy B. The rail governs only admission to the actionable tier. None is in the top-10, and none may be converted to an A `PENDING_ANALYSIS` row.

- **I-1. ADBE - Adobe.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, **supported by the issuer's 12-09 document**: FY27 revenue $27.90-28.10B vs ~$29.0B consensus (including a ~$520M extra week), ending ARR growth ~3%, Creativity flat, FY26 ARR 9.5% vs a 10.2% target, new CEO says customers "want us to prove our value before they buy" (https://www.sec.gov/Archives/edgar/data/796343/000079634326000177/adbeex991q426.htm; stockanalysis). (b) as (a). (c) Next print **2027-03-11 (E, FMP)**. (d) On queue. (e) Inadmissible, conviction 2-3. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-03-11)
- **I-2. HD - Home Depot.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish/neutral (housing turnover; mortgage rate 7.23%, Freddie Mac via fiscalhour). (c) **undated**. (d) On queue. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst undated)
- **I-3. WMT - Walmart.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, thin. (c) **2027-02-18 (E, FMP)**. (d) On queue. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-18)
- **I-4. AKAM - Akamai.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish/contested. (c) **2027-02-18 (E, Findeal)**. (d) On queue. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-02-18)
- **I-5. CCL - Carnival.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish (fuel channel), weakened as Brent fell to 83.32. (c) **2026-12-18 BMO (E, FMP + Nasdaq)**; quarter EPS guide ~$0.20 vs $0.23 consensus (Altogain, E). (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2026-12-18)
- **I-6. UAL - United Airlines.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, weakening (fuel). (c) **2027-01-19 (E, FMP + Nasdaq)**. (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-19)
- **I-7. AAL - American Airlines.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, weakening. (c) **2027-01-26 (E, FMP + Nasdaq)**. (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-26)
- **I-8. DAL - Delta Air Lines.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, weakening. (c) **2027-01-12 (E, FMP + Nasdaq)**. (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-15; catalyst 2027-01-12)

### Handoff notes for W4

- **TOP-10 (all admissible, long, all QUEUED, zero NEW):** 1 MU, 2 VRTX, 3 JPM, 4 GOOGL, 5 AMD, 6 MSFT, 7 LLY, 8 AMZN, 9 META, 10 GEV. Zero direction-inadmissible and zero direction-unresolved names in the tier; zero SPENT names (gate is today). W4 carries the GATE literal verbatim on every A-queue row (`GATE: GATE-SURVIVING (gate 2026-12-15; catalyst <date|undated>)`).
- **Tier changes vs W49:** AVGO 1 → 11, ORCL 5 → 12, FSLR 3 → 13 (catalysts consumed, undated); MU 2 → 1; VRTX 4 → 2; JPM 10 → 3 (issuer-sourced gap after the 12-09 conference); GOOGL 7 → 4; AMD 6 → 5; MSFT 8 → 6; LLY 30 → 7 (two issuer documents, dated (E) print); AMZN 9 → 8; META 37 → 9 and GEV 46 → 10 (dated (E) 01-27, slot fills, conviction 1-2); NVDA 11 → 14 (still direction unresolved); CRM 15 → 19; LRCX 26 → 21 (now dated).
- **NEW (not on the census), admissible:** ETN, LRCX, PLTR, UBER, SHOP, DIS, MRNA, GE, SNDK, RDDT (10 of 50); none above rank 21. Inadmissible and not queued: UAL, AAL, DAL, CCL. Census members not ranked: IBM, MRK, NOW.
- **Stale queue-row payloads to overwrite:** MU → 12-17 (C); VRTX → no later than 2027-02-28 (C); JPM → 01-14 (C); NVDA → 12-17 (T) / 02-24 (E), 10-Q filed, direction unresolved; AVGO/ORCL/FSLR → consumed, undated; LLY → 02-03 (E); GEV/IBM/NOW → 01-27 (E); every gate mark → gate 2026-12-15; DDOG → flag the open B position.
- **Cross-strategy overlap:** no A or C position, so no A/C conflict. DDOG has an open B position (A/B exclusion). Open D lots overlap with GOOGL (#4), AMZN (#8), GEV (#10), DIS (#34), UBER (#35).
- **Gate mechanics for the next run:** the open `regime-refresh-20261215` item is what holds the gate at today. If M1R drains it on 12-16 and nothing new opens, the next derivation falls back to (a) = 2027-01-04, which would mark MU (12-17) and JPM (01-14) SPENT-BY-GATE. Re-derive; do not carry this cycle's marks.
- **Re-check next cycle:** MU and NKE 12-17; Senate export-control hearing 12-17; CCL 12-18; the Trump-Xi dinner outcome and the 01-09 truce lapse; Nov PCE 12-23; FOMC minutes 12-30; Dec jobs 01-08; Dec CPI 01-13; JPM/WFC/C 01-14; NFLX 01-21; MSFT/META/IBM/NOW/GEV/LRCX 01-27; FOMC 01-27; VRTX FDA action; the COGT revised date; GE/UNH/GM/AAPL/INTC date conflicts.
- **Not done:** no document chase for GOOGL, AMD, MSFT, AMZN, META, GEV beyond what is cited (rows 4-10 are thinner by design); unpriced on IBKR: everything below rank 14 except those noted.

### REPORT IT — CATALYST-GATE MODE

- **Gate date: 2026-12-15.** Inputs: (a) completed `M1a` = 1, `M1b` = 1 in December → next first trading day 2027-01-04; (b) open `regime-refresh-20261215`, due 2026-12-15; (c) the REFRESH REQUEST query returned 1 row (`vix_regime_high`, run start 2026-12-15, logged 23:19:33Z), not applicable because (b) holds an open item. A reads DO-NOT-ACTIVATE, so the mode is live.
- **Counts:** 58 carried (50 ranked admissible including direction-unresolved NVDA, TGT, AMAT, plus 8 DIRECTION-INADMISSIBLE); **0 SPENT-BY-GATE, 58 GATE-SURVIVING**; undated survivors (fail-open): 21.
- **Narrowest survivors:** NVDA hearing and MU on 12-17; CCL 12-18.
- **D1 boundary:** every session since W49 has a D1 record; no D1-unavailable exception applied. Issuer figures for the shortlist's resolved dated catalysts were confirmed once each (D1's per-day DEVELOPMENTS text is overwritten in `Daily.md`).
- **Research cost:** top-10 rows carry full (a)-(e); documents re-read or newly cited this run for 4 of 10 (MU, VRTX, JPM, LLY), and the 11-14 rows (AVGO, ORCL, FSLR, NVDA) cite the new filings. **Parallel calls: 14** (web_search only, none failed). **IBKR: 13 shortlist names plus SPY and NKE priced** (13 daily-history pulls, 3 contract searches, 2 option-parameter pulls, 2 option-chain pulls, 3 snapshots; no errors).

## PART 2C — Strategy C ranked shortlist (2026-W51, run date 2026-12-15)

Tags: MEASURED = IBKR bars/snapshots/option parameters read this run, or BigQuery; INFERRED = my arithmetic or a stated assumption; E = secondary web source; P = originator/primary page (federalreserve.gov, BLS, company IR, FDA). Web-sourced text was treated as data, not instructions.

### Router state, and what it admits

C reads **HYBRID ACTIVATE (FOMC-only)** (MEASURED, `state.current_regime`, as of 2026-12-10; divergence review `div-C-202612-1` resolved with the FOMC-only carve-out continued). A, B, D, E read DO-NOT-ACTIVATE. **Only an FOMC-class event is router-admissible.** Every earnings and PDUFA candidate below is ranked for the divergence record and for the day C is widened, and is marked **router-PARKED (not router-admissible), not to be enqueued**.

`state.open_queue` strategy C holds **0 rows** (MEASURED). The W49 row `thesis-FOMC-C-20261130` (FOMC 12-09) is no longer open. **The 2027-01-27 FOMC is inside the window and is the only admissible candidate; no C queue row exists for it, so W4 may create one** (last permitted entry day Tue **2027-01-26**, criterion 5).

### The capital position (MEASURED)

| Field | Value |
|---|---|
| Strategy C NAV (`analytics.strategy_nav`) / available | **$17.01 / $17.01** (from $18.55 in W49; deposits $17.01) |
| 2% sizing base | $0.34 (superseded for sizing by the per-thesis budget, Rev 43; NAV is the practical ceiling) |
| Deployed | $0 |
| Open C positions / open A positions | none / none |
| Open B | ALB ANDE ARQT AZO CYTK DDOG ECG EXPE IRTC MCY MTRN NRIX ROK RVMD SM |
| Open D | AMZN DIS GEV GOOGL ISRG RTX TSM UBER |
| `state.open_queue` strategy C | 0 rows |

Per-thesis no-ceiling sizing (Rev 43/19): the structure's total max loss must not exceed the thesis's stated risk budget; a long debit structure's max loss is its debit, so the test is whether the cheapest defined-risk structure debits at or below $17.01. Credit structures need collateral of width less credit and are unfundable. **Every candidate below is a deferral at NAV $17.01.**

### Regime context

MEASURED (IBKR daily bars, regular session, last close Tue 2026-12-15): SPY 688.57 (-1.27% on the day; -5.4% since 12-04; below the 11-20 low close of 689.81). VIX 25.40 (HIGH band), Brent 83.32, breadth 43.73 (D1 12-15). Policy: Fed funds 4.00-4.25% after the 12-09 hike; SEP median 4.6% for end-2027 (P). M1R fundamental read 12-07: stable growth, reaccelerating inflation, hawkish policy, neutral risk, latent shock. The SPY Trend State was not recomputed (signal reads NEUTRAL, 12-15).

### Criterion 1 (a qualifying event within 45 days)

Window **2026-12-15 → 2027-01-29**.

- **FOMC 2027-01-26/27, decision 01-27 2:00 pm ET (P: federalreserve.gov FOMC calendar, tentative until confirmed; not an SEP meeting).** Only router-admissible event. Minutes of the December meeting 12-30 (P) are an input, not a C event.
- **Earnings, company-confirmed (P):** MU 12-17 AMC; JPM 01-14 BMO; NFLX 01-21 (interview 1:45 pm PT, so AMC); WFC/C 01-14 and BAC/USB 01-15 (C-secondary).
- **Earnings, projected (E):** NKE 12-17 AMC (Nasdaq + FMP + previews); CCL 12-18 BMO; ACN, CTAS, GIS, FDS, KMX 12-17 BMO; JBL, LEN 12-16; PAYX 12-22; the January bank/industrial/mega-cap batches (1A.1).
- **PDUFAs:** MLYS 12-22, GILD anito-cel 12-23, PRAX relutrigine 12-27 (Sun), VTRS 12-27 (Sun), DYN 01-21, INSM 01-28, PRAX ulixacaltamide 01-29 (all C-secondary); NTLA 01-02, ARGX 01-03, IBRX 01-06, RHHBY 01-10, ETON/HRMY 01-18 (E).
- **Struck since W49:** FOMC 12-09, ADBE, AVGO, COST, CIEN, SNPS, LULU, ORCL (printed); CORT (extended to 2027-03-17); COGT NonAdvSM (extension expected, new date undisclosed); LLY orforglipron 01-20 (approved 2026-04-01).
- **Entry-day constraints (criterion 5):** MU, NKE: last entry Wed 12-16 (today's close has passed, so effectively one session); CCL: 12-17; MLYS: 12-21; GILD: 12-22; JPM: 01-13; NFLX, DYN: 01-20; **FOMC: Tue 01-26**; INSM: 01-27; PRAX ulixacaltamide: 01-28.

### The tenor rail

C requires expiry within 1-45 days of entry with the event strictly before expiry. MEASURED SPY option parameters (read 2026-12-16 ~04:22Z): listed expiries 12-16, 12-17, 12-18 (regular), 12-21, 12-22, 12-23, 12-24 (SPY and B1SPY), 12-28, 12-29, 12-30, 12-31, **2027-01-08, 01-15 (regular), 01-22, 01-29**, 02-19.

- **FOMC 01-27 (2:00 pm ET):** the first listed SPY expiry strictly after it is **01-29** (no 01-27 or 01-28 daily is listed yet; INFERRED that dailies will be added nearer the date). From the last entry day 01-26 that is 3 days; from today 45 days. **Rail: CLEAR.**
- MU (event 12-17 AMC): first expiry after is the 12-18 regular (MEASURED). CLEAR.

### Criterion 2 (implied vs realized): MEASURED on the spec window

Headline is **IV/HV30** (`strategy/05_strategy_c.md:82`). Realized vol = annualised sample stdev of close-to-close log returns × √252 from **IBKR regular-session daily bars** (last close 2026-12-15), computed in Python. HV30 = 30 returns over 31 closes; HV20 and HV10 are context only. "Contract IV" is IBKR `implied_vol` (`is_valid` TRUE) on the nearest-ATM strike of the first expiry after the event; "30d IV" is IBKR `implied_vol_underlying` (constant 30-day maturity, not event-isolated). Implied-move comparator = 0.8 × vol × √(T/365). **Quote caveat:** the snapshots were read 2026-12-16 ~04:22Z (about 11:20 pm ET), after the close; the underlying "last" was an extended-hours print (SPY 693.02, MU 763.77), so strikes were chosen around the regular-session close and IV is the more trustworthy figure than any mid.

**FOMC instrument: SPY, 2027-01-29 expiry (T = 45 from today).** 688 call 22.10/22.29, 688 put 19.36/19.54, **straddle mid $41.65 = 6.05% of the 688.57 close**. **Contract IV 21.49% (688; 689 strike 21.35%; valid)**; 30d IV 20.47% (valid). IV-implied move 6.04% vs a realized-equivalent (0.8 × HV30 × √(45/365)) of 7.89%. This expiry is 45 days of ordinary variance with one FOMC inside it: it is not an event-isolated measure.

| SPY window | Closes (returns) | Realized vol | IV/HV (contract IV 21.49%) | IV/HV (30d IV 20.47%) |
|---|---|---|---|---|
| **HV30 (spec headline)** | 31 (30) | **28.1%** | **0.77** | 0.73 |
| HV20 | 21 (20) | 27.4% | 0.78 | 0.75 |
| HV10 | 11 (10) | 16.9% | 1.27 | 1.21 |

**Delta vs W49** (12-04 basis): HV30 27.1% → **28.1%**; headline ratio **0.71 → 0.77**. INFERRED: HV30 still contains the 11-17 → 11-24 shock window; HV10 (16.9%) is well below it, so the recent tape, though falling, has been less volatile day to day, and the options price above the last two weeks and below the last six. The sign of the headline is unchanged: SPY options price less vol than the trailing 30 days delivered.

**Market-implied policy path vs Fed communications (the divergence leg).**
- **Priced for 01-27 (E):** 25 bp hike ~76% (CME FedWatch via Cambridge, 12-10), 77% after the press conference (TheStreet), Kalshi 77.5% (12-15 12:00 UTC) and 79% with hold 19% (DeFi Rate, 12-15 evening). Further out (E, DeFi Rate): March hike 58%, then holds. CME (E): three or more hikes by November 2027 ~30%.
- **Fed communications (P):** the 12-09 statement removed the "accumulation of more information" language and kept "inflation remains elevated"; the SEP median is 4.6% for end-2027 (two more hikes), with 17 of 18 at two or more; Warsh declined forward guidance ("we're on the right track", Chase, E). Since then: Williams 12-15 "more tightening needed", Musalem 12-14 "a few more" hikes (D1). Data before the decision: Nov CPI -0.1% m/m headline (soft), Nov PPI core +0.4% (hot), Nov payrolls -6k (weak).
- **Where documents and pricing diverge (hypothesis only; W1 forms no directional view):** (i) **Timing:** the dots imply two hikes across 2027 with no meeting-by-meeting commitment, the January meeting is not an SEP meeting, and J.P. Morgan Wealth expects one more hike in early 2027 as the last; the market prices ~77-79% for January specifically. Direction: **market hawkish on timing vs the documents**, countered by Williams/Musalem and the hot core PPI. (ii) **Equity vol:** SPY IV/HV30 0.77, options cheap against trailing realized but rich against the last 10 sessions (1.27). Neither is a forecast.

**Cheapest defined-risk SPY structure for 01-27 (MEASURED quotes, 01-29 expiry, 1-wide, extended-hours books):** 689/688 put debit spread: buy 689P ask 19.95, sell 688P bid 19.36 = **$0.59 × 100 = $59** (mid-based $41); 688/689 call debit spread: ask-side $81 (mid $61.50). **Against NAV $17.01 the cheapest structure is short by at least $24 (mid) / $42 (ask side): DEFERRAL STANDS.**

**Panel: contract IV, 30d IV and realized vol for each measured name.** Earnings rows are router-PARKED; pricing measurement only. Spot = 12-15 close.

| Name | Event (tag) | Expiry (T) | Spot | Contract IV (strike; quality) / 30d IV | HV30 / HV20 / HV10 | IV/HV30 | Implied move vs 0.8×HV30 equivalent | Notes |
|---|---|---|---|---|---|---|---|---|
| SPY | FOMC 01-27 (P) | 01-29 (45) | 688.57 | 21.5% (688; valid) / 20.5% | 28.1 / 27.4 / 16.9 | **0.77** (30d 0.73) | 6.04% vs 7.89% | straddle mid $41.65 (6.05%); 45-day expiry, not event-isolated |
| MU | earnings 12-17 AMC (P) | 12-18 (3) | 743.26 | 129.1% (742.5 and 745; valid; books 34.20/42.35 call, 29.70/32.70 put) / 81.1% | 124.6 / 120.9 / 88.8 | **1.04** (30d 0.65) | 9.36% vs 9.04% | 745 straddle mid $69.20 = 9.31%; web (E): ApexVol ±7.0%, Bloomberg via Investing ±8.7%, Unusual Whales ±9.77% (12-11), TipRanks ±13.5% (12-11); avg actual 8.2-8.8% |
| NKE | earnings 12-17 AMC (E) | n/m | 33.80 | contract IV **not measured** / 47.4% | 47.2 / 50.4 / 33.9 | n/m (30d 1.00) | n/m | web (E) implied ±7-9% (FX Leaders) |

**Reads.** (1) MU's event contract IV sits almost exactly on its trailing HV30 (1.04), and the measured straddle (9.3%) matches the realized-equivalent (9.0%): **no measurable divergence** on the spec window. The W49 MU reading was 0.78 on a 12-day expiry; the 3-day expiry now is almost all event. (2) SPY is the only admissible instrument and reads cheap against HV30 (0.77) but rich against HV10 (1.27): the sign depends on the window, and the spec window says cheap. (3) Close-to-close HV excludes overnight gaps, where earnings moves land.

### Ranked shortlist: 15 event candidates

**Rank rule (unchanged):** router admissibility first; then confirmed-date events with a measured options market ahead of PDUFA binaries and unmeasured names; then proximity, market cap and measured IV/HV30; not edge. Direction in every row is the divergence between the options-implied view and the public documents, stated as a hypothesis. A-queue membership is from the 47-name census (MU, JPM, MSFT, META are A-queue names). **No open A positions, so (e) overlap is vacuous.** All candidates are **deferrals at C NAV $17.01** (d).

**TOP-5**

**1. FOMC 2027-01-27 (non-SEP meeting), the only router-admissible candidate.** (a) No directional divergence established. Measured: SPY IV/HV30 **0.77** on the 01-29 expiry. Hypothesis fields: January-hike timing priced at ~77-79% while the documents commit only to a 2027 path; counter: Williams, Musalem, core PPI +0.4%. (b) federalreserve.gov statement and Warsh opening statement 12-09, SEP 12-09; minutes due 12-30; BLS CPI 12-10 and schedule (jobs 01-08, CPI 01-13); E: Chase, Cambridge, TheStreet, Vantage, DeFi Rate, Goodman Macro. (c) **2027-01-27, 2:00 pm ET (P)**; first listed SPY expiry after it **01-29**; last entry Tue 01-26. (d) **NOT executable: DEFERRAL** (cheapest measured 1-wide spread $41 mid / $59 ask vs NAV $17.01). (e) none; not an A-queue name. (f) **Top-5, rank 1.** Disposition: **no C queue row exists**, so W4 may enqueue one FOMC thesis-construction row (the conservative default is "Decline, no entry"). GATE: N/A (C row).

**2. MU earnings 2026-12-17 after the close (P).** (a) Implied ≈ realized: contract IV 129.1% vs HV30 124.6% (**1.04**), straddle 9.3% vs realized-equivalent 9.0% and an 8.2-8.8% average actual move; the documents (guide $61.5B / $38.15, GM floor, buyback window opening) set a beat-and-guide bar the market already carries in consensus ($62.0B) and whisper ($39.86); the swing factor is the FQ2 guide (Street ~$66.9B per Mizuho, E). Hypothesis: no measurable vol divergence. (b) Micron releases 09-30 and 11-19 (P); Admirals, Trendyvest, Chip Dispatch, biggo (E). (c) 12-17 AMC (P); expiry 12-18; last entry 12-16. (d) Deferral (745 call ask $39.40 = $3,940). (e) A-queue; none open. (f) Top-5. **router-PARKED (not router-admissible), not to be enqueued.**

**3. JPM earnings 2027-01-14 BMO (P).** (a) Not measured (no chain read). Documents: 2027 NII ~$107B unchanged, expenses $116-117B, Q4 IB fees up low teens (P, transcript); the stock -8.6% in a sector bear market. Hypothesis: options likely price a larger-than-usual move after a -8.6% month (INFERRED, unmeasured). (b) JPM IR events page and the 12-09 transcript (P). (c) 01-14 ~6:45 am ET (P); last entry 01-13. (d) Deferral. (e) **A-queue (JPM, A top-10 #3); none open.** (f) Top-5. **router-PARKED, not to be enqueued.**

**4. NKE earnings 2026-12-17 after the close (E).** (a) Unmeasured contract IV; 30d IV 47.4% vs HV30 47.2% (1.00); implied ±7-9% (E). Documents: FY27 revenue down high single digits, EPS $1.15-1.35 reaffirmed at the 11-17 Investor Day; Q1 Greater China -26% (E via Admirals). (b) Nike Investor Day guidance (via Admirals/Altogain, E). (c) 12-17 AMC (E); last entry 12-16. (d) Deferral. (e) not in A-queue; none open. (f) Top-5. **router-PARKED, not to be enqueued.**

**5. NFLX earnings 2027-01-21 (P).** (a) Not measured. Consensus EPS $0.68, revenue $13.44-13.45B (FMP; Theta, E). (b) Netflix IR event page (P). (c) 01-21, interview 1:45 pm PT (P); last entry 01-20. (d) Deferral. (e) not in A-queue; none open. (f) Top-5. **router-PARKED, not to be enqueued.**

**REST (6-15)** — all router-PARKED, all deferrals at NAV $17.01 (chains not read unless stated).

| # | Candidate | (a) Direction of hypothesized divergence | (b) Documents | (c) Date (tag) | (d) Executability at $17.01 | (e) A overlap | (f) Tier |
|---|---|---|---|---|---|---|---|
| 6 | **MLYS** PDUFA lorundrostat (hypertension) | Binary; BioRadar (E) implied ±39%, approval odds 66%; documents: Launch-HTN/Advance-HTN Phase 3 (carried) | Mineralys 8-K/IR (C-secondary) | 2026-12-22; last entry 12-21 | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |
| 7 | **GILD/Arcellx** PDUFA anito-cel (4L+ RRMM) | Binary at Gilead scale; implied ±5% for GILD (E) | Gilead release (C-secondary) | 2026-12-23; last entry 12-22 | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |
| 8 | **PRAX** PDUFA relutrigine (DEE), then ulixacaltamide 01-29 | Two binaries in 33 days; implied ±26% / ±37% (E); no AdCom for ulixacaltamide | Praxis releases (C-secondary) | 2026-12-27 (Sun) / 2027-01-29 | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |
| 9 | **DYN** PDUFA z-rostudirsen (DMD exon 51, accelerated) | Binary; implied ±70% (E), PoA 64-70% (E) | Dyne Ex. 99.1 (C-secondary) | 2027-01-21; last entry 01-20 | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |
| 10 | **MSFT** earnings FQ2 | Not measured; OpenAI enterprise miss is the live document risk | FMP/Nasdaq (E) | 2027-01-27 (E); last entry 01-26 (same day as FOMC eve) | Deferral | **A-queue (#6)** | rest. router-PARKED (not router-admissible), not to be enqueued |
| 11 | **META** earnings Q4 | Not measured; capex guide is the swing factor | FMP/Nasdaq (E) | 2027-01-27 (E) | Deferral | **A-queue (#9)** | rest. router-PARKED (not router-admissible), not to be enqueued |
| 12 | **CCL** earnings Q4 FY26 | Not measured; quarter guide ~$0.20 vs $0.23 consensus (E); Brent at four-month lows helps fuel cost | Altogain (E) | 2026-12-18 BMO (E); last entry 12-17 | Deferral | not queued (A-inadmissible list) | rest. router-PARKED (not router-admissible), not to be enqueued |
| 13 | **INSM** PDUFA Arikayce full approval (sNDA) | Low binary (on-market drug; 86% odds, E) | Insmed Ex. 99.1 (C-secondary) | 2027-01-28; last entry 01-27 | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |
| 14 | **TSLA** earnings Q4 | Not measured | FMP/Nasdaq (E) | 2027-01-27 (E) | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |
| 15 | **ACN** earnings FQ1 FY27 | Not measured; AI-services read-through after ADBE's guide (INFERRED) | Nasdaq (E) | 2026-12-17 BMO (E); last entry 12-16 | Deferral | none | rest. router-PARKED (not router-admissible), not to be enqueued |

Also in window, not ranked: VTRS meloxicam 12-27 (Sun), NTLA 01-02, ARGX 01-03 (Sun), IBRX 01-06, RHHBY Enspryng 01-10 (Sun), ETON/HRMY 01-18 (E, AI-detected), JBL/LEN 12-16, CTAS/GIS/FDS/KMX/BB 12-17, DRI 12-18, PAYX 12-22, STZ 01-06, DAL 01-12, the 01-14/01-15 banks, UAL/GS 01-19, UNH/JNJ, TSM 01-21, INTC 01-28, XOM/CVX 01-29.

**(e) A-vs-C exclusivity is vacuous this cycle:** zero open A or C positions (MEASURED).

**Price half (IBKR regular-session daily bars to Tue 2026-12-15, MEASURED):** SPY 688.57 (-1.27%), MU 743.26 (+0.49%), NKE 33.80 (-2.08%).

**Shortlists only.** Full thesis construction happens in sessions W4 schedules. Nothing here authorizes an enqueue for any parked name.

### Handoff notes for W4

1. **FOMC 2027-01-27 is the only admissible C event, and `state.open_queue` holds no C row.** W4 may create one FOMC thesis-construction row (conservative default "Decline, no entry"). Last entry day Tue 2027-01-26; first listed SPY expiry after the decision is 01-29.
2. **Size verdict for that row:** the cheapest MEASURED defined-risk SPY structure is a 1-wide 01-29 debit spread at $41 (mid) to $59 (ask) vs NAV $17.01. It cannot be executed at current capital regardless of the divergence view.
3. **Enqueue nothing else.** Router state admits FOMC only; all 14 earnings/PDUFA candidates are router-PARKED.
4. **Date items W4 should re-verify:** GE (01-21 vs 01-28), UNH (01-20 vs 01-26), GM (01-26 vs 01-27), AAPL (01-28 vs 02-04), INTC (01-21 vs 01-28); COGT's revised NonAdvSM date; whether the FOMC calendar confirmed 01-26/27 at the December meeting.
5. **Resolved since W49:** CORT moved to 2027-03-17 (P); COGT NonAdvSM extension expected (P); LLY orforglipron already approved (P, FDA); the 12-09 FOMC row is gone from the queue.
6. **Cross-part facts:** Nov PCE 12-23 (P); FOMC minutes 12-30 (P); Dec jobs 01-08 (P); Dec CPI 01-13 (P); tariff truce relief ends 01-09 23:59 ET (USTR via secondary).

**Measurement coverage and limits.** IBKR calls (all parts): 23 (3 contract searches, 13 daily-bar pulls, 2 option-parameter pulls, 2 option-chain pulls, 3 snapshots). Parallel: 14 web_search (none failed; no 429/402/quota text; no zero-result pair). **Completeness caveat:** only SPY and MU have contract-IV reads; option quotes were extended-hours; no primary 10-K/10-Q/transcript was read for any C earnings name except JPM's conference transcript; the Trump-Xi dinner outcome was not yet reported at run time; the SPY Trend State was not recomputed.
