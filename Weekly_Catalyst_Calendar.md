2026-W49

# Weekly Catalyst Calendar — Strategies A and C

**Run date 2026-12-06** (Sunday, `weekly_sun`), ISO week 2026-W49 (ISO week of today's run date, the same week W2/W3 stamp this cycle). The upcoming trading week opens Monday 2026-12-07; this is context, not the marker.

**Windows.** Strategy A: 6 months, **2026-12-06 → 2027-06-06**. **The effective confirmed-earnings horizon is 2026-12-18, 12 days out.** Vendor coverage is sparse beyond it, and A-queue names without a forward date get a per-name (E) fallback. Strategy C: 45 days, **2026-12-06 → 2027-01-20**. The FOMC decision on 2026-12-09 falls on day 3, and the minutes on 2026-12-30 fall on day 24.

**Standing FMP constraint.** The plan tier gives only a sparse mega-cap sample of earnings dates (`FMP-earn-horizon`, `OWNER_ACTIONS.md`). This is a standing constraint and is deliberately NOT re-alerted.
- The orchestrator pulled the calendar in 4 chunks of at most 60 days and got 78 deduplicated rows.
- The last near-term row is CCL on 2026-12-18, the same terminal date as in W47. Nothing is listed from 2026-12-19 to 2027-01-10. After that come the January–February mega-cap rows, and FUBO on 2027-04-30 is the last row.
- The orchestrator enumerated the near term from the Nasdaq key-less per-day calendar: every weekday 2026-11-30 → 2027-01-22, 200 rows at market cap ≥ $2B.
- Bulk enumeration of the market-cap/ADV universe is also plan-gated. This is a standing constraint and is not re-alerted.

**FLEET BLACKOUT AND THE D1 BOUNDARY (MEASURED, `ops.run_log` / `state.fleet_blackout_days`).**
- D1/D2/D2a/D3 halted on 2026-11-25. No routine ran from 2026-11-27 to 2026-12-05, apart from one D1 catch-up for 11-26.
- **W1 did not run on 2026-11-29**, so ISO week 2026-W48 has no calendar of its own. The existing `period_missed` alert `2ec39933` already records that miss. This file covers the missed period: the "Printed since the last W1" subsection runs from 2026-11-23 to 2026-12-04, and every row below is re-dated from 2026-12-06. The CURRENT-period marker is used (multi-period output rule).
- D1's last `research-screen` records cover sessions through 2026-11-24. **D1 was genuinely unavailable for sessions 2026-11-25 → 2026-12-04.** The reuse-D1 boundary therefore applied only to the 11-22/11-23/11-24 records (INTU, NVDA, CRWD–Zscaler, HPE, ADI, KYMR, Sanofi–Insmed). For the gap, each part ran only the minimum source checks needed to keep the forward calendar and shortlists correct: did a dated catalyst occur, its headline outcome, and its next date. No broad news scan was run.
- The structural Friday-session gap (12-04) was closed for prices from IBKR regular-session bars.

**Metered calls this run: 4 FMP + 37 Parallel, with no SEARCH GUARD event (no tool failure, no 429/quota text, no zero-result pair). One `ops.web_calls` row was written per call.**
- FMP: 4 `calendar/earnings-calendar` calls, all made by the orchestrator.
- Parallel: 35 `web_search` and 2 `web_fetch` calls, split across the sub-agents: earnings 9, events 12, A shortlist 7, C shortlist 9.
- The sub-agents made no FMP calls. Nasdaq `curl` fetches and IBKR reads are key-less or free and owe no telemetry row.
- **Call-timestamp caveat:** the sub-agents logged approximate `call_ts` values, written after the calls ran. Each target is the verbatim query or URL.

**CATALYST-GATE (Rev 52):** the gate date is **2026-12-06**.
- (a): completed `M1a` = 0 and `M1b` = 0 in December. The first trading day, 12-01, has passed, so (a) = today (fail-open).
- (b): no open `regime-refresh` item.
- (c): the REFRESH REQUEST query returned 1 row, `geopolitical_qualifying_event` (2026-11-23), which gives D2a's next run, 2026-12-06.
- Result: **0 SPENT-BY-GATE and every candidate GATE-SURVIVING.** Details are in PART 2A.

## PART 1A — Strategy A universe, 6-month window (2026-12-06 → 2027-06-06)

Tags: **(C)** issuer-confirmed ((C-secondary) = issuer notice seen through a copy or a search snippet); **(E)** estimated/vendor; **(T)** tentative. A calendar date is a schedule, never evidence that a print happened. Page-derived text appears only as extracted facts with source URLs. FMP was NOT called by this part; the two shared CSVs were read as untrusted data. Metered calls this part: 9 Parallel web_search calls, 0 web_fetch, 0 FMP (log: part1_earnings_calls.json; call_ts values are approximate, recorded when the log was written). Calls 4, 7 and 8 sent 6 queries and the tool ran only the first 5 (dropped: "Lennar fourth quarter 2026 earnings date", "Netflix Q4 2026 earnings interview date January 2027", "Ciena fiscal fourth quarter 2026 results date December 10"); the Lennar and Ciena dates were still found in other calls. Paychex and Carnival results did not surface.

### 1A.0 — Coverage header

**FMP shape (MEASURED from fmp_earnings_calendar_2026-12-06.csv, orchestrator pull ~07:45Z, 4 chunks, 78 deduped rows):**

| Chunk / span | Rows | Notes |
|---|---|---|
| C1 2026-12-06 -> 2027-02-04 | 53 | 4 rows to 12-18 (ADBE 12-09, COST 12-10, NKE 12-17, CCL 12-18), dead zone, then 49 rows 2027-01-11 -> 02-04 |
| C2 2027-02-04 -> 2027-04-05 | 31 (7 overlap on 02-04) | last dense day 2027-02-25 (BIDU, ETSY, RKT), then RIOT 03-01, TGT 03-02, BILI 03-04, NIO 03-09, DOCU 03-16, BABA 03-18, FDX 03-25 |
| C3 2027-04-05 -> 2027-06-04 | 1 | FUBO 2027-04-30 |
| C4 2027-06-04 -> 2027-06-06 | 0 | nothing |

- **Terminal near-term row: CCL 2026-12-18 = 12 days from run date. Dead zone 2026-12-19 -> 2027-01-10 (23 days, zero FMP rows).** Same terminal date as W47 (ninth week; standing plan-tier constraint, not re-alerted). No FMP row 2027-05-01 -> 2027-06-06, so the back 5 weeks of the A window have NO vendor dates (a coverage gap, not an absence of earnings).
- FMP vs W47 (compared table to CSV): DAL 2027-01-13 -> **01-12**; ETSY 02-18 -> **02-25**; newly present ZM 02-24, BILI 03-04, NIO 03-09, DOCU 03-16; every other shared symbol unchanged (FDX and FUBO still carry two dates each, (T)).

**Nasdaq per-day counts (MEASURED, >= $2B, key-less calendar, 200 rows).** Printed 11-30 2, 12-01 14, 12-02 14, 12-03 22, 12-04 0. Forward: 12-07 1, 12-08 20, 12-09 5, 12-10 6, 12-14 2, 12-15 2, 12-16 5, 12-17 12, 12-18 5, 12-21 -> 01-04 0, 01-05 2, 01-06 10, 01-07 1, 01-12 4, 01-13 6, 01-14 6, 01-15 10, 01-19 17, 01-20 25, 01-21 6, 01-22 4. Rows in the C window 12-07 -> 01-20: **139**; 01-21 -> 01-22: 10. Note the Nasdaq pull lists a 01-19 row "SPCX Space Exploration Technologies Corp." ($1,884B, EPS est $0.31, 7 estimates); it is Nasdaq-only, not in FMP, not researched, treated as unverified vendor data (E) and not carried into the calendar.

**Cross-check FMP vs Nasdaq inside 2026-12-07 -> 2027-01-20 (MEASURED).** FMP has 14 rows in the span. **9 agree on date** (ADBE 12-09, COST 12-10, NKE 12-17, CCL 12-18, DAL 01-12, JPM 01-14, BAC 01-15, NFLX 01-19, UAL 01-19). **3 disagree** (C: FMP 01-14 vs Nasdaq 01-13; WFC: FMP 01-14 vs Nasdaq 01-13; GS: FMP 01-19 vs Nasdaq 01-21). **2 are FMP-only** (TLRY 01-11, below the $2B Nasdaq filter; UNH 01-20, absent from the Nasdaq >= $2B pull). One further disagreement sits just outside FMP's in-window rows: **JNJ FMP 01-26 vs Nasdaq 01-20**. Issuer resolution (this run): FMP was right on C, WFC, GS and JNJ; Nasdaq was wrong on all four. Nasdaq was also wrong on MS (01-21; issuer 01-14, FMP has no MS row) and HEICO (12-17; issuer 12-15). 125 of the 139 Nasdaq in-window rows have no FMP row at all (FMP thin coverage), so FMP cannot cross-check them.

**A-queue (47 names, MEASURED census, unchanged vs W47) vs Nasdaq.** Forward date inside the C window (5): **AVGO 12-09, ADBE 12-09, ORCL 12-14, MU 12-17, JPM 2027-01-14**. Printed in the Nasdaq printed span 11-30 -> 12-04 (5): MRVL, OKTA, NTAP (12-01), CRM, SNOW (12-02). Printed 11-23/11-24 (3, from the W47 forward rows): HPE, CRWD, DELL. **Remaining 34 A-queue names have no Nasdaq forward date inside the C window** (AAPL, AKAM, AMAT, AMD, AMZN, ANET, CAT, CEG, COP, CSCO, CVX, DDOG, FSLR, GEV, GOOGL, HD, IBM, INTC, INTU, LLY, META, MRK, MSFT, NBIS, NOW, NVDA, PANW, QCOM, SMCI, TGT, TTWO, VRTX, WMT, XOM); their (E)/(C) dates are in 1A.2 and 1A.10.

### 1A.1 — Earnings, inside the 45-day C window (2026-12-07 -> 2027-01-20)

**Enumeration.** All 139 Nasdaq forward rows >= $2B dated 2026-12-07 -> 2027-01-20, listed with no market-cap cut. After issuer corrections: JNJ drops out (issuer 01-26), MS and GS come in from Nasdaq 01-21 (issuer 01-14 and 01-19), and UNH is added from FMP only, so the effective in-window list is 141 rows (the table prints 142 lines because the struck JNJ line is kept for audit). Time codes BMO before open, AMC after close, n.s. not supplied (Nasdaq). Date column: struck-through = Nasdaq value that the issuer overrides, bold = issuer date. Status (C) = issuer notice read this run via Parallel search excerpts (URL in Source); (E) = Nasdaq only (FMP noted where it has a row). Held-position flags are not available to this part. Only 26 rows are issuer-confirmed; the other rows were not searched (budget), so they are (E), not unconfirmed-by-search-failure.

| Ticker | Name | Date (Nasdaq; struck = corrected) | Timing | Status | Mcap | A-queue | Source |
|---|---|---|---|---|---|---|---|
| TOL | Toll Brothers, Inc. | 2026-12-07 | AMC | (C) | $13B |  | Toll Brothers release 2026-11-10, investors.tollbrothers.com/news-and-events/press-releases/2026/11-10-2026-213031044 (results after close Mon 12-07; call Tue 12-08 8:30 am ET) |
| BHP | BHP Group Limited | 2026-12-08 | n.s. | (E) | $192B |  | Nasdaq calendar |
| SNPS | Synopsys, Inc. | 2026-12-08 | AMC | (C) | $82B |  | Synopsys release 2026-11-05, investor.synopsys.com/news/news-details/2026/Synopsys-Announces-Earnings-Release-Date-For-Fourth-Quarter-and-Fiscal-Year-2026 (Tue 12-08 after close; call 2:00 pm PT) |
| AZO | AutoZone, Inc. | 2026-12-08 | BMO | (C) | $51B |  | AutoZone release 2026-11-11, about.autozone.com/news-releases/news-release-details/autozone-release-first-quarter-fiscal-2027-earnings-december-8 (before open Tue 12-08; call 10:00 am ET) |
| SUNB | Sunbelt Rentals Holdings, Inc. | 2026-12-08 | BMO | (E) | $35B |  | Nasdaq calendar |
| CASY | Caseys General Stores, Inc. | 2026-12-08 | AMC | (E) | $26B |  | Nasdaq calendar |
| SAIL | SailPoint, Inc. | 2026-12-08 | BMO | (E) | $16B |  | Nasdaq calendar |
| GME | GameStop Corporation | 2026-12-08 | n.s. | (E) | $13B |  | Nasdaq calendar |
| LULU | lululemon athletica inc. | 2026-12-08 | AMC | (E) | $11B |  | Nasdaq calendar |
| NAVN | Navan, Inc. | 2026-12-08 | AMC | (E) | $7.9B |  | Nasdaq calendar |
| CNM | Core & Main, Inc. | 2026-12-08 | BMO | (E) | $7.9B |  | Nasdaq calendar |
| OLLI | Ollie's Bargain Outlet Holdings, Inc. | 2026-12-08 | BMO | (E) | $5.5B |  | Nasdaq calendar |
| AVAV | AeroVironment, Inc. | 2026-12-08 | AMC | (E) | $5.5B |  | Nasdaq calendar |
| BRZE | Braze, Inc. | 2026-12-08 | AMC | (E) | $5.3B |  | Nasdaq calendar |
| ASO | Academy Sports and Outdoors, Inc. | 2026-12-08 | BMO | (E) | $4.1B |  | Nasdaq calendar |
| KFY | Korn Ferry  | 2026-12-08 | BMO | (E) | $3.9B |  | Nasdaq calendar |
| THO | Thor Industries, Inc. | 2026-12-08 | BMO | (E) | $3.8B |  | Nasdaq calendar |
| BRC | Brady Corporation | 2026-12-08 | BMO | (E) | $3.5B |  | Nasdaq calendar |
| UNFI | United Natural Foods, Inc. | 2026-12-08 | BMO | (E) | $3.0B |  | Nasdaq calendar |
| WLY | John Wiley & Sons, Inc. | 2026-12-08 | BMO | (E) | $2.4B |  | Nasdaq calendar |
| WLYB | John Wiley & Sons, Inc. | 2026-12-08 | BMO | (E) | $2.4B |  | Nasdaq calendar |
| AVGO | Broadcom Inc. | 2026-12-09 | AMC | (C) | $1,643B | A-QUEUE | Broadcom release 2026-11-09, investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026 (Wed 12-09 after close; call 2:00 pm PT) |
| ADBE | Adobe Inc. | 2026-12-09 | AMC | (C) | $85B | A-QUEUE | Adobe IR calendar, adobe.com/investor-relations/calendar.html (Q4 and FY2026 call Wed 12-09 2:00 pm PT; undated page, no release text read) |
| CHWY | Chewy, Inc. | 2026-12-09 | BMO | (E) | $8.2B |  | Nasdaq calendar |
| CPB | The Campbell's Company | 2026-12-09 | BMO | (E) | $7.0B |  | Nasdaq calendar |
| MTN | Vail Resorts, Inc. | 2026-12-09 | AMC | (E) | $4.9B |  | Nasdaq calendar |
| COST | Costco Wholesale Corporation | 2026-12-10 | AMC | (C) | $485B |  | Costco IR event pages, investor.costco.com/events-and-presentations/events/event-details/2026/Q1-2027-Earnings-Results-2026-Z57h_BiEq5/default.aspx (results 12-10 1:15 pm PT) and .../Q1-2027-Earnings-Call/default.aspx (call 2:00 pm PT) |
| CIEN | Ciena Corporation | 2026-12-10 | BMO | (C) | $42B |  | Ciena release 2026-11-12, ciena.com/about/newsroom/press-releases/ciena-announces-reporting-date-and-web-broadcast-for-fiscal-fourth-quarter-and-year-end-2026-results (before open Thu 12-10; broadcast 8:30 am ET) |
| BIRK | Birkenstock Holding plc | 2026-12-10 | BMO | (E) | $5.6B |  | Nasdaq calendar |
| PL | Planet Labs PBC | 2026-12-10 | AMC | (E) | $4.4B |  | Nasdaq calendar |
| FIZZ | National Beverage Corp. | 2026-12-10 | n.s. | (E) | $3.6B |  | Nasdaq calendar |
| UEC | Uranium Energy Corp. | 2026-12-10 | BMO | (E) | $3.2B |  | Nasdaq calendar |
| ORCL | Oracle Corporation | 2026-12-14 | AMC | (C) | $326B | A-QUEUE | Oracle IR FAQ, oracle.com/corporate/investor_relations/faq.html: "Second Quarter Fiscal Year 2027 earnings will be announced on December 14, 2026" (page undated; no dated press release found; timing is Nasdaq only) |
| ABVX | Abivax SA | 2026-12-14 | AMC | (E) | $7.0B |  | Nasdaq calendar |
| HEI | Heico Corporation | ~~2026-12-17~~ -> **2026-12-15** | n.s. | (C-secondary) | $51B |  | HEICO notice 2026-12-01 (copy at accessnewswire.com/newsroom/en/aerospace-and-defense/heico-corporation-announces-regular-quarterly-conference-call-1548135) (C-secondary): results after NYSE close Tue 12-15, call Wed 12-16 9:00 am ET. Nasdaq 12-17 is WRONG by two days |
| HEI.A | Heico Corporation | ~~2026-12-17~~ -> **2026-12-15** | n.s. | (C-secondary) | $51B |  | same HEICO notice as HEI (both share classes). Nasdaq 12-17 is WRONG |
| NDSN | Nordson Corporation | 2026-12-15 | AMC | (E) | $19B |  | Nasdaq calendar |
| WOR | Worthington Enterprises, Inc. | 2026-12-15 | AMC | (E) | $2.9B |  | Nasdaq calendar |
| JBL | Jabil Inc. | 2026-12-16 | BMO | (C) | $27B |  | Jabil release 2026-12-02, investors.jabil.com/news/news-details/2026/Jabils-First-Quarter-of-Fiscal-Year-2027-Earnings-Announcement-Set/default.aspx (before open Wed 12-16; call 8:30 am ET) |
| LEN | Lennar Corporation | 2026-12-16 | AMC | (C) | $19B |  | Lennar release 2026-12-02, investors.lennar.com/press-releases/2026/12-02-2026-213019513 (results after close Wed 12-16; call Thu 12-17 11:00 am ET) |
| LEN.B | Lennar Corporation | 2026-12-16 | AMC | (C) | $19B |  | same Lennar release (both classes) |
| TTC | Toro Company (The) | 2026-12-16 | BMO | (E) | $10B |  | Nasdaq calendar |
| ABM | ABM Industries Incorporated | 2026-12-16 | BMO | (E) | $3.2B |  | Nasdaq calendar |
| MU | Micron Technology, Inc. | 2026-12-17 | AMC | (C) | $862B | A-QUEUE | Micron release 2026-11-19 (investors.micron.com, GlobeNewswire; carried W47, not re-read this run): Thu 12-17, call 2:30 pm MT. Nasdaq now 12-17 (agrees; W47 Nasdaq said 12-16) |
| ACN | Accenture plc | 2026-12-17 | BMO | (C) | $167B |  | Accenture release 2026-12-01, newsroom.accenture.com/news/2026/accenture-to-announce-first-quarter-fiscal-2027-results and investor.accenture.com/news-and-events/events-calendar (call Thu 12-17 8:00 am ET, release before the call) |
| CTAS | Cintas Corporation | 2026-12-17 | n.s. | (C) | $87B |  | Cintas release 2026-12-03, cintas.com/about/newsroom/details/news/2026/12/03/cintas-corporation-announces-webcast-for-second-quarter-fiscal-year-2027-results (results Thu 12-17; webcast 10:00 am ET) |
| NKE | Nike, Inc. | 2026-12-17 | AMC | (C) | $54B |  | NIKE release 2026-11-20, investors.nike.com/news-events/press-releases/detail/580/nike-inc-announces-second-quarter-fiscal-2027-earnings-and-conference-call (Thu 12-17 ~1:15 pm PT after close; call 2:00 pm PT) |
| GIS | General Mills, Inc. | 2026-12-17 | BMO | (C) | $18B |  | General Mills release 2026-11-19, investors.generalmills.com/press-releases/press-release-details/2026/General-Mills-to-Webcast-Fiscal-2027-Second-Quarter-Earnings-Results-on-December-17-2026/default.aspx (release that morning; Q&A 8 am CT) |
| KEP | Korea Electric Power Corporation | 2026-12-17 | n.s. | (E) | $13B |  | Nasdaq calendar |
| FDS | FactSet Research Systems Inc. | 2026-12-17 | BMO | (E) | $11B |  | Nasdaq calendar |
| KMX | CarMax Inc | 2026-12-17 | BMO | (E) | $7.1B |  | Nasdaq calendar |
| BB | BlackBerry Limited | 2026-12-17 | BMO | (E) | $6.3B |  | Nasdaq calendar |
| KBH | KB Home | 2026-12-17 | n.s. | (E) | $2.9B |  | Nasdaq calendar |
| PAYX | Paychex, Inc. | 2026-12-18 | n.s. | (E) | $41B |  | Nasdaq calendar |
| CCL | Carnival Corporation Ltd. | 2026-12-18 | n.s. | (E) | $40B |  | Nasdaq calendar; FMP 2026-12-18 agrees |
| DRI | Darden Restaurants, Inc. | 2026-12-18 | BMO | (C) | $28B |  | Darden release 2026-11-18, investor.darden.com/news-releases/news-release-details/darden-restaurants-release-fiscal-2027-second-quarter-results (before open Fri 12-18; call 8:30 am ET) |
| LW | Lamb Weston Holdings, Inc. | 2026-12-18 | n.s. | (E) | $7.2B |  | Nasdaq calendar |
| CAG | ConAgra Brands, Inc. | 2026-12-18 | n.s. | (E) | $7.1B |  | Nasdaq calendar |
| AIR | AAR Corp. | 2027-01-05 | n.s. | (E) | $4.6B |  | Nasdaq calendar |
| PENG | Penguin Solutions, Inc. | 2027-01-05 | n.s. | (E) | $2.8B |  | Nasdaq calendar |
| STZ | Constellation Brands Inc | 2027-01-06 | n.s. | (E) | $24B |  | Nasdaq calendar |
| JEF | Jefferies Financial Group Inc. | 2027-01-06 | n.s. | (E) | $9.8B |  | Nasdaq calendar |
| MSM | MSC Industrial Direct Company, Inc. | 2027-01-06 | n.s. | (E) | $6.6B |  | Nasdaq calendar |
| ACI | Albertsons Companies, Inc. | 2027-01-06 | n.s. | (E) | $5.6B |  | Nasdaq calendar |
| PSMT | PriceSmart, Inc. | 2027-01-06 | AMC | (E) | $5.4B |  | Nasdaq calendar |
| APLD | Applied Digital Corporation | 2027-01-06 | n.s. | (E) | $4.9B |  | Nasdaq calendar |
| AZZ | AZZ Inc. | 2027-01-06 | n.s. | (E) | $4.0B |  | Nasdaq calendar |
| UNF | Unifirst Corporation | 2027-01-06 | n.s. | (E) | $3.6B |  | Nasdaq calendar |
| CALM | Cal-Maine Foods, Inc. | 2027-01-06 | n.s. | (E) | $3.1B |  | Nasdaq calendar |
| RGC | Regencell Bioscience Holdings Limited | 2027-01-06 | n.s. | (E) | $2.6B |  | Nasdaq calendar |
| AYI | Acuity Inc. | 2027-01-07 | BMO | (E) | $9.9B |  | Nasdaq calendar |
| BNY | The Bank Of New York Mellon Corporation  | 2027-01-12 | n.s. | (E) | $100B |  | Nasdaq calendar |
| DAL | Delta Air Lines, Inc. | 2027-01-12 | n.s. | (E) | $55B |  | Nasdaq calendar; FMP 2027-01-12 agrees |
| BMNR | BitMine Immersion Technologies, Inc. | 2027-01-12 | n.s. | (E) | $8.3B |  | Nasdaq calendar |
| CNXC | Concentrix Corporation | 2027-01-12 | n.s. | (E) | $2.0B |  | Nasdaq calendar |
| INFY | Infosys Limited | 2027-01-13 | n.s. | (E) | $52B |  | Nasdaq calendar |
| HOMB | Home BancShares, Inc. | 2027-01-13 | n.s. | (E) | $5.5B |  | Nasdaq calendar |
| UCB | United Community Banks, Inc. | 2027-01-13 | n.s. | (E) | $4.1B |  | Nasdaq calendar |
| FUL | H. B. Fuller Company | 2027-01-13 | n.s. | (E) | $2.7B |  | Nasdaq calendar |
| JPM | J P Morgan Chase & Co | 2027-01-14 | BMO | (C) | $852B | A-QUEUE | JPMorganChase release 2025-05-21 (jpmorganchase.com/ir/news/2025/jpmc-announces-conference-calls-to-review-first-quarter-second-quarter-third-quarter-and-fourth-quarter-2026-earnings): Q4 2026 Thu 2027-01-14, results ~6:45 am ET, call 8:30 am ET; the 2026-10-27 update changed only Q4 2027 (to 2028-01-13) and left Q4 2026 unchanged |
| MS | Morgan Stanley | ~~2027-01-21~~ -> **2027-01-14** | BMO | (C) | $272B |  | Morgan Stanley release 2026-02-19, morganstanley.com/press-releases/morgan-stanley-schedules-4q-and-fy-2026-investor-call (Thu 2027-01-14 ~7:30 am ET; call 9:30 am ET). Nasdaq 01-21 is WRONG: row moves INTO the C window |
| WFC | Wells Fargo & Company | ~~2027-01-13~~ -> **2027-01-14** | n.s. | (C) | $243B |  | Wells Fargo IR, wellsfargo.com/about/investor-relations/quarterly-earnings (Q4 2026 Thu 2027-01-14, 10 am ET call; release ~7:00 am ET) and newsroom.wf.com 2026-02-20 release. Nasdaq 01-13 is WRONG by one day |
| C | Citigroup Inc. | ~~2027-01-13~~ -> **2027-01-14** | n.s. | (C) | $195B |  | Citi IR events page, citigroup.com/global/investors/events-and-presentations (Q4 2026 call Thu 2027-01-14 11:00 am ET) and Citi release 2025-09-12 (results ~8 am ET). Nasdaq 01-13 is WRONG by one day |
| SNX | TD SYNNEX Corporation | 2027-01-14 | n.s. | (E) | $19B |  | Nasdaq calendar |
| RPM | RPM International Inc. | 2027-01-14 | n.s. | (E) | $14B |  | Nasdaq calendar |
| CMC | Commercial Metals Company | 2027-01-14 | n.s. | (E) | $6.5B |  | Nasdaq calendar |
| WDFC | WD-40 Company | 2027-01-14 | n.s. | (E) | $3.1B |  | Nasdaq calendar |
| NEOG | Neogen Corporation | 2027-01-14 | n.s. | (E) | $2.4B |  | Nasdaq calendar |
| BAC | Bank of America Corporation | 2027-01-15 | BMO | (C) | $328B |  | Bank of America release 2026-03-19, newsroom.bankofamerica.com/content/newsroom/press-releases/2026/03/bank-of-america-announces-fourth-quarter-2026-and-quarterly-2027 (Fri 2027-01-15, ~6:45 am ET; call 8:30 am ET) |
| HDB | HDFC Bank Limited | 2027-01-15 | n.s. | (E) | $144B |  | Nasdaq calendar |
| IBN | ICICI Bank Limited | 2027-01-15 | n.s. | (E) | $131B |  | Nasdaq calendar |
| USB | U.S. Bancorp | 2027-01-15 | BMO | (E) | $89B |  | Nasdaq calendar |
| PNC | PNC Financial Services Group, Inc. (The) | 2027-01-15 | n.s. | (E) | $85B |  | Nasdaq calendar |
| STT | State Street Corporation | 2027-01-15 | n.s. | (E) | $45B |  | Nasdaq calendar |
| MTB | M&T Bank Corporation | 2027-01-15 | n.s. | (E) | $30B |  | Nasdaq calendar |
| RF | Regions Financial Corporation | 2027-01-15 | n.s. | (E) | $22B |  | Nasdaq calendar |
| WIT | Wipro Limited | 2027-01-15 | n.s. | (E) | $21B |  | Nasdaq calendar |
| BOKF | BOK Financial Corporation | 2027-01-15 | n.s. | (E) | $7.2B |  | Nasdaq calendar |
| SPCX | Space Exploration Technologies Corp. | 2027-01-19 | n.s. | (E) | $1,884B |  | Nasdaq calendar |
| NFLX | Netflix, Inc. | 2027-01-19 | n.s. | (E) | $245B |  | Nasdaq calendar; FMP 2027-01-19 agrees |
| GS | The Goldman Sachs Group, Inc. | ~~2027-01-21~~ -> **2027-01-19** | BMO | (C) | $243B |  | Goldman Sachs release 2025-12-18, goldmansachs.com/pressroom/press-releases/2025/updated-conference-call-number-for-4q25-and-2026-earnings-results (Q4 2026 Tue 2027-01-19, ~7:30 am ET; call 9:30 am ET); FMP agrees 01-19. Nasdaq 01-21 is WRONG: row moves INTO the C window (was outside Nasdaq window) |
| MMM | 3M Company | 2027-01-19 | n.s. | (E) | $99B |  | Nasdaq calendar |
| FAST | Fastenal Company | 2027-01-19 | n.s. | (E) | $62B |  | Nasdaq calendar |
| FITB | Fifth Third Bancorp | 2027-01-19 | n.s. | (E) | $45B |  | Nasdaq calendar |
| DHI | D.R. Horton, Inc. | 2027-01-19 | n.s. | (E) | $39B |  | Nasdaq calendar |
| UAL | United Airlines Holdings, Inc. | 2027-01-19 | n.s. | (E) | $35B |  | Nasdaq calendar; FMP 2027-01-19 agrees |
| IBKR | Interactive Brokers Group, Inc. | 2027-01-19 | n.s. | (E) | $35B |  | Nasdaq calendar |
| KEY | KeyCorp | 2027-01-19 | n.s. | (E) | $21B |  | Nasdaq calendar |
| WTFC | Wintrust Financial Corporation | 2027-01-19 | n.s. | (E) | $9.7B |  | Nasdaq calendar |
| ZION | Zions Bancorporation N.A. | 2027-01-19 | n.s. | (E) | $8.7B |  | Nasdaq calendar |
| FNB | F.N.B. Corporation | 2027-01-19 | n.s. | (E) | $5.7B |  | Nasdaq calendar |
| OZK | Bank OZK | 2027-01-19 | n.s. | (E) | $5.3B |  | Nasdaq calendar |
| HWC | Hancock Whitney Corporation | 2027-01-19 | n.s. | (E) | $4.6B |  | Nasdaq calendar |
| SFBS | ServisFirst Bancshares, Inc. | 2027-01-19 | n.s. | (E) | $4.1B |  | Nasdaq calendar |
| NIC | Nicolet Bankshares Inc. | 2027-01-19 | n.s. | (E) | $3.4B |  | Nasdaq calendar |
| SFNC | Simmons First National Corporation | 2027-01-19 | n.s. | (E) | $3.0B |  | Nasdaq calendar |
| SCHW | The Charles Schwab Corporation | 2027-01-20 | n.s. | (E) | $156B |  | Nasdaq calendar |
| PLD | Prologis, Inc. | 2027-01-20 | n.s. | (E) | $122B |  | Nasdaq calendar |
| TRV | The Travelers Companies, Inc. | 2027-01-20 | n.s. | (E) | $82B |  | Nasdaq calendar |
| KMI | Kinder Morgan, Inc. | 2027-01-20 | n.s. | (E) | $74B |  | Nasdaq calendar |
| TEL | TE Connectivity plc | 2027-01-20 | n.s. | (E) | $62B |  | Nasdaq calendar |
| TFC | Truist Financial Corporation | 2027-01-20 | n.s. | (E) | $56B |  | Nasdaq calendar |
| TDY | Teledyne Technologies Incorporated | 2027-01-20 | n.s. | (E) | $31B |  | Nasdaq calendar |
| HAL | Halliburton Company | 2027-01-20 | n.s. | (E) | $26B |  | Nasdaq calendar |
| CFG | Citizens Financial Group, Inc. | 2027-01-20 | n.s. | (E) | $25B |  | Nasdaq calendar |
| CACI | CACI International, Inc. | 2027-01-20 | n.s. | (E) | $16B |  | Nasdaq calendar |
| PNFP | Pinnacle Financial Partners, Inc. | 2027-01-20 | n.s. | (E) | $14B |  | Nasdaq calendar |
| RDY | Dr. Reddy's Laboratories Ltd | 2027-01-20 | n.s. | (E) | $13B |  | Nasdaq calendar |
| ALLY | Ally Financial Inc. | 2027-01-20 | n.s. | (E) | $11B |  | Nasdaq calendar |
| KNX | Knight Transportation, Inc. | 2027-01-20 | n.s. | (E) | $11B |  | Nasdaq calendar |
| ONB | Old National Bancorp | 2027-01-20 | n.s. | (E) | $8.7B |  | Nasdaq calendar |
| RLI | RLI Corp. | 2027-01-20 | n.s. | (E) | $6.1B |  | Nasdaq calendar |
| MMYT | MakeMyTrip Limited | 2027-01-20 | n.s. | (E) | $4.9B |  | Nasdaq calendar |
| FULT | Fulton Financial Corporation | 2027-01-20 | n.s. | (E) | $4.1B |  | Nasdaq calendar |
| CVBF | CVB Financial Corporation | 2027-01-20 | n.s. | (E) | $3.6B |  | Nasdaq calendar |
| BKU | BankUnited, Inc. | 2027-01-20 | n.s. | (E) | $2.8B |  | Nasdaq calendar |
| BANC | Banc of California, Inc. | 2027-01-20 | n.s. | (E) | $2.5B |  | Nasdaq calendar |
| BANR | Banner Corporation | 2027-01-20 | n.s. | (E) | $2.5B |  | Nasdaq calendar |
| FBK | FB Financial Corporation | 2027-01-20 | n.s. | (E) | $2.4B |  | Nasdaq calendar |
| FBNC | First Bancorp | 2027-01-20 | n.s. | (E) | $2.4B |  | Nasdaq calendar |
| UNH | UnitedHealth Group (FMP-only; absent from Nasdaq >=$2B pull) | 2027-01-20 | BMO (vendor) | (T) | n/a |  | FMP 01-20 (EPS est 2.28, lastUpdated 2026-12-03); howmanytradingdays.com/earnings/unh projects Tue 2027-01-26 (an SEC-history projection, not an announcement). No issuer notice found. Conflict unresolved |
| JNJ | Johnson & Johnson | ~~2027-01-20~~ -> 2027-01-26 | n.s. | (C) | $636B |  | J&J release 2026-08-31, investor.jnj.com/investor-news/news-details/2026/Johnson--Johnson-to-Host-Investor-Conference-Call-on-Third-Quarter-Results ("fourth-quarter date of Tuesday, January 26th, 2027"); FMP agrees 01-26. Nasdaq 01-20 is WRONG: row moves OUT of the C window |

### 1A.2 — Earnings beyond the C window to the 6-month end (2027-01-21 -> 2027-06-06)

FMP rows (all (E); FMP is the only vendor source; none dated after 2027-04-30):

| Date | Tickers (FMP) |
|---|---|
| 2027-01-21 | GE · TSM |
| 2027-01-26 | AAL · BA · HCA · JNJ · LMT |
| 2027-01-27 | GM · META · MSFT · SBUX · T · TSLA |
| 2027-01-28 | INTC · NOK · V |
| 2027-01-29 | CVX · SOFI · VZ · XOM |
| 2027-02-01 | DIS · PLTR |
| 2027-02-02 | AMD · FDX · FUBO · PEP · PFE · PYPL |
| 2027-02-03 | ABBV · GOOGL · SNAP · UBER |
| 2027-02-04 | AAPL · AMZN · CARR · MGM · RBLX · SIRI · SONY |
| 2027-02-09 | F · HOOD · KO |
| 2027-02-10 | CSCO · SHOP |
| 2027-02-11 | COIN · PINS · RIVN · ROKU |
| 2027-02-12 | MRNA |
| 2027-02-18 | WMT |
| 2027-02-23 | LCID |
| 2027-02-24 | NVDA · ZM |
| 2027-02-25 | BIDU · ETSY · RKT |
| 2027-03-01 | RIOT |
| 2027-03-02 | TGT |
| 2027-03-04 | BILI |
| 2027-03-09 | NIO |
| 2027-03-16 | DOCU |
| 2027-03-18 | BABA |
| 2027-03-25 | FDX |
| 2027-04-30 | FUBO |

Nasdaq >= $2B rows 2027-01-21 -> 01-22 (10, all (E) except where corrected): TSM 01-21 (FMP agrees), BLK 01-21, JBHT 01-21, FHN 01-21, SLB 01-22, ERIC 01-22, FCNCA 01-22, BAH 01-22; MS and GS listed there are corrected into the C window (1A.1). Issuer-confirmed additions this run: **JNJ 2027-01-26 (C)**, JPM Q1/Q2/Q3 2027 calls 04-13 / 07-13 / 10-12 and Q4 2027 call now **2028-01-13** (C, JPMorganChase release 2026-10-27, jpmorganchase.com/ir/news/2026/jpmc-updates-2027-earnings-release-date-info; earlier release 2026-03-04 had 2028-01-14). UNH: FMP 01-20 vs vendor projection 01-26, no issuer notice (T).

**Per-name (E) fallback for A-queue names with no Nasdaq forward date (CARRIED from W47 unless the source says this run; not re-searched except as marked).**

| Ticker | Event | Date | Tag | Source |
|---|---|---|---|---|
| GEV | Q4 2026 webcast | 2027-01-27 7:30 am ET | (C) carried | gevernova.com events page (W47) |
| MSFT / META | FQ2 FY27 / Q4 2026 | 2027-01-27 | (E) | FMP this run (unchanged) |
| INTC | Q4 2026 | 2027-01-28 | (E) | FMP this run |
| CAT | Q4 2026 | 2027-01-28 BMO | (E) carried | earningsmadness (W47) |
| IBM / NOW | Q4 2026 | 2027-01-27 AMC | (E) carried | W47 vendors |
| XOM / CVX | Q4 2026 | 2027-01-29 | (E) | FMP this run |
| AMD | Q4 2026 | 2027-02-02 | (E) | FMP this run |
| MRK | Q4 2026 / Q1 2027 | 2027-02-02 / 04-29 | (C) carried | merck.com (W47); FMP has no MRK row |
| SMCI | FQ2 FY27 | 2027-02-02 | (E) carried | findeal only (W47) |
| GOOGL | Q4 2026 | 2027-02-03 | (E) | FMP this run |
| QCOM | FQ1 FY27 | 2027-02-03 AMC | (E) carried | W47 vendors |
| LLY | Q4 2026 | 2027-02-02 or 02-03 | (E) vendors differ | W47 |
| AMZN / AAPL | Q4 2026 / FQ1 FY27 | 2027-02-04 | (E) | FMP this run; AAPL vendor conflict 2027-01-28 carried from W47 |
| DDOG | Q4 2026 | 2027-02-09 BMO | (E) carried | W47 |
| CSCO | FQ2 FY27 | 2027-02-10 | (E) | FMP this run |
| ANET / VRTX / AMAT | Q4 2026 / Q4 2026 / FQ1 FY27 | 2027-02-11 | (E) carried | W47 vendors |
| WMT | FQ4 FY27 | 2027-02-18 | (E) | FMP this run (post-11-19 print) |
| AKAM | Q4 2026 | 2027-02-18 AMC | (E) carried | W47 vendors |
| FSLR / CEG | Q4 2026 | 2027-02-23 / 02-23 or 02-25 | (E) carried | W47 |
| NVDA | FQ4 FY27 | 2027-02-24 | (E) | FMP this run (lastUpdated 2026-12-06) |
| TGT | FQ4 | 2027-03-02 | (E) | FMP this run |
| NTAP | FQ3 / FQ4 FY27 | target 2027-03-04 / 2027-06-03 | (C) issuer target carried | NetApp release 2026-11-10 (W47); not re-read |
| AVGO / ORCL / MU | next quarter | ~2027-03-03 / ~03-09 / ~03-17 | (E) carried | W47 projections |
| JPM | Q1 2027 | 2027-04-13 | (C) | JPMorganChase release 2026-10-27 (above) |

No post-print dates were researched this run for CRWD, CRM, SNOW, OKTA, MRVL, HPE, DELL, HD, PANW, INTU (undated; (E) pattern projections would be guesses and are not made). **No date at all found: COP, NBIS, TTWO** (unchanged from W47; not re-searched).

### Printed since the last W1 (2026-11-23 -> 2026-12-04)

Scope: W1 2026-11-29 did not run (fleet blackout), so the span since the last W1 (2026-11-22) is 11-23 -> 12-04. These drop out of the forward calendar. **Nasdaq 11-30 -> 12-04 rows (52 at >= $2B)** plus the **W47 forward rows 11-23 -> 11-25** are scheduled-date evidence only. Non-queue names' outcomes were NOT researched (D1 was down 11-25 -> 12-04; minimum check only).

- 11-23 (W47 forward rows): HPE, A, TCOM, ZM, SYM, J. 11-24: DELL, ADI, BHP, MDT, ADSK, WDAY, DLTR, HPQ, BBY, NTNX, BURL, SJM, DKS. 11-25: DE, LI. (Plus 19 W47 rows < $10B.) Orchestrator D1 records state CRWD printed 11-23 and also HPE 11-23, ADI 11-24, DLTR 11-24 (D1 records, not re-verified here).
- 11-30: RBRK, CHA. 12-01: MRVL, OKTA, NTAP, CPRT, TCOM, CRDO, MDB, GTLB, HQY, BOX, NIO, VSTS, ASAN, NCNO. 12-02: CRM, BMO, BNS, SNOW, NTSK, FIVE, DCI, DSGX, VFS, M, SIG, AEO, KEN, LYCA. 12-03: RY, TD, CM, VEEV, KR, DG, ULTA, IOT, DOCU, BF.A, BF.B, GWRE, COO, HRL, S, SAIC, TTAN, PATH, VSXY, PVH, AGX, DOO. 12-04: none.
- **W47 vs now, flagged:** CRWD was carried in W47 as (C) 2026-12-01 AMC (release 2026-11-04); the issuer's actual results release is dated **2026-11-23** (MEASURED), so the W47 date was superseded, evidently with the Zscaler agreement (that link is INFERRED). **ZS** (W47 (C) 12-02) does not appear in the Nasdaq 12-02 rows; not a queue name, not researched.

**A-queue printers, issuer-confirmed (outcomes are the issuer's headline numbers plus noted price reaction; MEASURED unless marked):**

| Ticker | Release date | Source | One-line headline |
|---|---|---|---|
| HPE | 2026-11-23 AMC (FQ4 FY26) | hpe.com/us/en/newsroom/press-release/2026/11/hpe-reports-fiscal-2026-fourth-quarter-results.html | Revenue $14.5B (+50%), non-GAAP EPS $1.43 vs outlook $1.20-1.30, FY27 guide raised (revenue +27-35%, EPS $5.05-5.35); stock -16.3% on 11-24 per D1 record (orchestrator) |
| CRWD | 2026-11-23 (FQ3 FY27) | ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-third-quarter-fiscal-year-2027-financial | Record net new ARR $419M, ending ARR $6.26B (+27%), revenue $1.58B (+28%); definitive agreement to acquire Zscaler; stock -8.9% per D1 (orchestrator) |
| DELL | 2026-11-24 AMC (FQ3 FY27) | investors.delltechnologies.com/news-events/press-releases/detail/1665/dell-technologies-delivers-third-quarter-fiscal-2027-financial-results | Revenue $54.9B (+103%), non-GAAP EPS $9.45, AI server revenue $22.0B, FY27 revenue guide $202B, extra $25B buyback; stock reaction not measured |
| MRVL | 2026-12-01 (FQ3 FY27) | investor.marvell.com/news-events/press-releases/detail/1045/... | Record revenue $3.155B (+52%), non-GAAP EPS $1.11, Q4 guide $3.9B +/-5%, FY28 outlook raised again, Lumentum deal update (close targeted by end of calendar 2027); stock reaction not measured |
| OKTA | 2026-12-01 AMC (FQ3 FY27) | investor.okta.com/news-and-events/news-releases/news-details/2026/Okta-Announces-Third-Quarter-Fiscal-Year-2027-Financial-Results/default.aspx; cnbc.com/2026/12/01/okta-okta-earnings-q3-2027-.html | Revenue $834M (+12%), non-GAAP EPS $1.04 vs $0.93 expected; raised FY outlook but Q4 revenue guide $837-841M vs $838M expected (CNBC); stock reaction not measured |
| NTAP | 2026-12-01 AMC (FQ2 FY27) | sec.gov/Archives/edgar/data/1002047/000119312526483686/ntap-ex99_1.htm | Record revenue $2.30B (+35%), non-GAAP EPS $2.84 vs guide $2.54-2.64, FY27 revenue/EPS guidance raised; stock reaction not measured |
| CRM | 2026-12-02 AMC (FQ3 FY27) | salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/; cnbc.com/2026/12/02/salesforce-crm-q3-earnings-report-2027.html | Revenue $11.6B (+13%), non-GAAP EPS $4.14 vs $3.44 expected, FY27 revenue midpoint raised $75M; Q4 guide $12.14-12.29B reported by CNBC as short of estimates and shares "down more than 10% in premarket" (search snippet, price not verified) |
| SNOW | 2026-12-02 AMC (FQ3 FY27) | sec.gov/Archives/edgar/data/1640147/000164014726000046/fy2027q3earnings.htm | Product revenue $1.68B (+45%), revenue $1.74B (+43%), NRR 129%, RPO $9.57B (+21%); stock reaction not measured |

Not printed in this span among A-queue names: all other 39 (unchanged).

### 1A.4 — Product launches, keynotes, developer events (2026-12-06 → 2027-06-06)

Occurred / rolled off (dated before 2026-12-06): AWS re:Invent (AWS site not read; AMD events page lists 12-01 → 12-05, Dealroom lists 11-30 → 12-04: ended either way). NVIDIA GTC Washington D.C. 11-30 → 12-03 took place: NVIDIA blog coverage shows Ian Buck unveiling Kyber Galaxy (orbital Vera Rubin NVL72 with SpaceX, launch 2027) on 12-01 and Jensen Huang speaking on an agent-safety panel 12-02 (blogs.nvidia.com/gtc-washington-dc-2026-news/ and /blog/jensen-huang-agent-safety-panel-gtc-dc). Who delivered the 12-01 2-4 pm ET "keynote" is UNRESOLVED (W47 flagged it uncertain; blog says "NVIDIA leaders opened the conference"). UBS Global Technology and AI Conference ran 11-30 → 12-03 (technologyconference.com); MU 12-01 and HPE 12-02 fireside occurrence not verified. Black Friday/Cyber Week elapsed.

| Ticker/Event | Name | Type | Date | Tag | Source |
|---|---|---|---|---|---|
| — | NeurIPS 2026, Sydney | AI research conference | 2026-12-06 → 12-12 | C | amd.com/en/corporate/events.html |
| — | Wells Fargo TMT Summit (KLA webcast 12-08); Raymond James TMT; UBS Media & Comms | Investor conferences | 2026-12-07 → 12-09 | C-secondary | technologyconference.com (2026-12-01) |
| HPE, SNOW | Barclays Global Technology Conference, San Francisco (SNOW CEO 12-09 7:35 am PT) | Investor conference | 2026-12-09 → 12-10 | C-secondary (Δ was HPE-only 12-09) | technologyconference.com |
| NVDA | NVIDIA Q3 FY27 Form 10-Q (filed late; see 1A.6) | Filing deadline, not an event | 2026-12-09 | C-secondary | ndtvprofit.com 2026-12-05; stocktitan.net 12-04 |
| — | Nasdaq-100 annual reconstitution, mid-Dec | Index | ~2026-12 mid | E carried | W47, not re-verified |
| — | S&P 500 quarterly rebalance: Cheniere and Roivant join, Alexandria RE and Mosaic leave, effective before the open **Mon 2026-12-21** (S&P DJI release 2026-12-04, 5:59 pm ET) | Index | 2026-12-21 | C-secondary (reported by stocktitan.net) | stocktitan.net/articles/stock-market-today-live-december-4-2026. Δ replaces W47's "S&P rebalance 12-18 (E)": effective date is 12-21 |
| TTWO, GOOGL, AMD, NVDA, QCOM, INTC (exhibitors) | CES 2027, Las Vegas; media days 01-04 and 01-05 at Mandalay Bay; show 01-06 → 01-09 | Trade show | 2027-01-06 → 01-09 | **C (Δ E → C)** | ces.tech (CTA); nvidia.com/en-us/events/ces |
| GOOGL | Waymo co-CEO Tekedra Mawakana CES keynote, Venetian Palazzo Ballroom, 01-05 6:30 pm PT | Keynote | 2027-01-05 | C-secondary | beebulletin.com CES guide (2026-12-01) citing ces.tech keynotes page; ces.tech lists her as a 2027 keynote speaker |
| TTWO | Take-Two chairman/CEO Strauss Zelnick, C Space keynote with Geoff Keighley | Keynote | 2027-01 (day not seen) | C-secondary (date UNRESOLVED) | ces.tech press release 2026-12-02 (title seen) |
| — | Lenovo (Yuanqing Yang) keynote at Sphere 01-06 5 pm PT; Warner Music (Kyncl) 01-06; WPP 01-06 | Keynotes | 2027-01-06 | C-secondary | beebulletin.com / ces.tech |
| NVDA | NVIDIA at CES 2027, Fontainebleau showcase; CES Foundry 01-06 | Exhibit | 2027-01-06 → 01-09 | C | nvidia.com/en-us/events/ces |
| — | Nomura@CES (01-05 → 01-06); ROTH meetings at CES | Investor meetings | 2027-01-05 → 01-09 | C-secondary | technologyconference.com |
| — | NRF 2027 Retail's Big Show, New York | Trade show | 2027-01-10 → 01-12 | C-secondary | dealroom.co/events |
| — | J.P. Morgan Healthcare Conference, San Francisco | Investor conference | 2027-01-11 → 01-14 | C-secondary (Δ E → C-secondary; listing text truncated) | dealroom.co/events |
| CSCO | Cisco Live EMEA, London | Developer/customer event | 2027-02-08 → 02-12 | C | amd.com events page (third-party listing of the event) |
| — | Citi Global Industrial Tech and Transportation Conference, Miami | Investor conference | 2027-02-16 → 02-18 | C-secondary | technologyconference.com |
| — | MWC Barcelona; GDC Festival of Gaming (San Francisco) | Trade shows | 2027-03-01 → 03-04 | C | amd.com events page; applescoop.org (cites GSMA/GDC organizers) |
| — | Deutsche Bank Media, Internet and Telecom Conference | Investor conference | 2027-03-01 → 03-03 | C-secondary | technologyconference.com |
| — | Morgan Stanley TMT Conference, San Francisco | Investor conference | 2027-03-08 → 03-11 | C-secondary | technologyconference.com |
| — | OFC, Los Angeles | Trade show | 2027-03-07 → 03-11 | C | amd.com events page |
| NVDA | NVIDIA GTC 2027, San Jose McEnery Convention Center (hybrid) | Developer conference | **2027-03-14 → 03-18** | C (company FAQ). Conflict: themodelpress.com and dealroom.co list 03-15 → 03-18; NVIDIA's own FAQ governs | nvidia.com/gtc/faq (acquired 2026-11-24) |
| — | Apple spring launches (iPhone 18e, iPad, MacBook per Bloomberg report, unconfirmed) | Product launch | late 2027-02 → 03 | E (not announced) | applescoop.org (2026-12-04) |
| GOOGL | Google I/O | Developer event | mid/late 2027-05 | T (not announced) | applescoop.org |
| MSFT | Microsoft Build | Developer event | 2027-05 or 06 | T (not announced) | applescoop.org |
| — | Computex, Taipei | Trade show | 2027-06-01 → 06-04 | C | applescoop.org (cites TAITRA); themodelpress.com |
| AAPL | WWDC 2027 | Developer event | week of 2027-06-07 expected (outside window by one day) | E, not announced | applescoop.org |
| GOOGL | Waymo multi-city robotaxi launches | Product | 2026 year only | T carried | W47 (year has 25 days left; no date) |

### 1A.5 — Analyst and investor days

Rolled off: Nutrien 11-30 (not verified), McGraw Hill/Sotera earlier. Carried rows not re-verified unless stated.

| Ticker/Event | Name | Type | Date | Tag | Source |
|---|---|---|---|---|---|
| NU | Nu Holdings first Investor Day, New York City, in person + webcast investors.nu | Investor day | 2026-12-08 (Tue) | C | Nu release 2026-09-02 (nu.com/en/newsroom/company/...); Nu 6-K filed 2026-09-02 (sec.gov) |
| LOW | Lowe's 2026 Analyst and Investor Conference, NYC, 8:00 am ET, webcast | Investor day | 2026-12-09 (Wed) | C | corporate.lowes.com release 2026-11-19 |
| NKE | Nike investor day "Fall 2026" | Investor day | undated | T carried (no date; fall 2026 ends 12-21) | W47 |
| UNH | UnitedHealth investor conference | Investor day | "early 2026-12" | E carried, not verified | W47 |
| CAG | Conagra Brands Investor Day, NYSE, 12 pm ET | Investor day | 2027-01-26 | C (Δ NEW) | conagrabrands.com release 2026-11-09 |
| CACI | CACI Investor Day, Melbourne FL (webcast) | Investor day | 2027-02-18 | C-secondary (Δ NEW) | technologyconference.com |
| JPM | JPMorganChase Investor Day | Investor day | 2027-02-22 | C carried, not re-fetched | W47 |
| NVMI | Nova Ltd Investor Day, Nasdaq MarketSite NYC, 10:30 am ET | Investor day | 2027-03-09 | C (Δ NEW) | Nova release 2026-11-02 (novami.com) |

### 1A.6 — Regulatory, legal, trade and macro

PDUFA rows are mirrored in 1B.3. Macro rows are mirrored in the Macro section. Occurrence of items dated 11-23 to 12-05 is stated where a source was read.

**Occurred / resolved since the W47 file (sources read this run)**
- **NVDA, SEC and Congress.** Reuters 2026-11-20: SEC enforcement staff scrutinizing Nvidia accounting practices (two anonymous sources). Huang testified in closed House session 12-01, and Nvidia's top lawyer 12-02; Huang appeared at the public Senate Banking hearing Thu 12-03 (NPR 12-01; CNN 12-03; Bloomberg 12-03: Huang "aware there's SEC discussions", does not know details). Attorney General Blanche said Nvidia is not the target of a DOJ criminal investigation on chip sales (CNBC 12-02). **NVDA filed Form 12b-25 (NT 10-Q) on 2026-12-04 at 4:45 pm ET** (sec.gov, "q3fy27nt10-q.htm"): board independent investigation (opened 11-08) of Huang's relationship with a former Megaspeed executive, policy violations, possible export-control violations; material weaknesses in ICFR; **non-reliance** on management's ICFR conclusion and PwC's ICFR report in the FY2026 10-K and on disclosure-controls conclusions in the 10-K and the Q1/Q2 FY27 10-Qs; re-evaluating certain controlled-product shipments to Taiwan. 10-Q due to be filed within the 5-calendar-day extension = **Wed 2026-12-09** (NDTV Profit 12-05; stocktitan.net 12-04). Huang due at a closed House Intelligence Committee hearing **2026-12-10** (NDTV Profit 12-05, secondary). Trump 12-04: Huang's fate "up largely to the senators" (Politico). NVDA closed -7.81% on 12-04 (stocktitan.net). Board reinstated Huang as CEO 11-23 (NVIDIA newsroom). NVDA next earnings 2027-02-24 per FMP (orchestrator fact) is now uncertain given the late 10-Q (note only).
- **Section 232 polysilicon and derivatives (FSLR and solar): took effect 12:01 am ET Fri 2026-12-04** (Proclamation 11052 of 2026-08-06): 15% ad valorem on ingots, wafers, cells, modules; minimum import prices $21/kg polysilicon, $100/kg ingots and wafers, $0.22/W cells, $0.38/W modules; Commerce clarification notice FR Doc. 2026-24712 filed 12-02, prints in the Federal Register **2026-12-07**; CBP guidance CSMS 70580692 on 12-03 (tariff.gatewaylines.com; pv-tech.org 12-02; ghy.com). Replaces W47's "(C) carried, not re-verified".
- **Employment Situation (Nov) printed 12-04 8:30 am ET: payrolls -6,000 vs +86,000 survey** (stocktitan.net citing BLS/CNBC; secondary). bls.gov schedule confirms the date.
- **UNP–NSC: not superseded.** UP customer notice CN2026-23 and STB 08-18 decision: preliminary DOJ/USDOT comments due 12-03 (outcome not read); Federal Register notice of acceptance of responsive applications 12-18; responses 02-16; rebuttals 03-29; hearing TBD (after 03-29); final briefs 05-28; final decision within 90 days of record close. STB decision of 2026-11-18 set 11-27 (noon) comments on completeness of the responsive (CPKC) application and 12-01 replies (stb.gov). W47's "possibly superseded" is resolved.

| Ticker/Event | Name | Type | Date | Tag | Source |
|---|---|---|---|---|---|
| — | Congress: **Government funding CR (P.L. 119-103) expires 11:59 pm ET** | Budget deadline | **2026-12-11** | C (law); outcome open | congress.gov/crs-product/R49353; congress.gov H.R.6500. Status 12-03 to 12-05: Senate leaders hope to release text over the weekend of 12-05/06; options are a narrow stopgap (likely to March) or a mega-package adding FY27 NDAA, farm bill, possible tax/health items; Iran-war funding language is the main dispute; Thune filed cloture on a shell bill (Ukraine assistance) as vehicle 12-03; Speaker Johnson: House "at the mercy of the Senate"; DeLauro to file a CR (Roll Call 12-03; The Hill 12-03; Deseret 12-05). Mandatory-program payments covered into early January 2027 (CRS) |
| — | NDAA FY2027 text expected week of 12-07; Congress scheduled end of session 12-17/18 | Legislative | 2026-12-07 week | C-secondary (Rogers/Smith statement; Roll Call 12-03); end-of-session date carried from W47 | Roll Call |
| NVDA | NVIDIA 10-Q extension deadline | Filing | 2026-12-09 | C-secondary | ndtvprofit.com |
| NVDA | House Intelligence Committee closed hearing (Huang) | Hearing | 2026-12-10 | C-secondary | ndtvprofit.com 2026-12-05 |
| — | BIS interim final rule, advanced computing (foundry/OSAT licensing, designer attestation; published Federal Register 2026-11-19, docket 261116-0005); savings clause for shipments en route as of 11-19 runs to **2026-12-21** | Chip-export rule | 2026-11-19; 2026-12-21 | C (Federal Register); effect on specific names not assessed | federalregister.gov/documents/full_text/html/2026/11/19/2026-23529.html. CRS (everycrsreport, 12-02): AI Diffusion Rule formally rescinded Nov 2026. US-China commission 11-18 recommendation to codify a foundry-capacity certification is a proposal, not law (digitalelectronics blog, secondary). Affiliates-rule stay (to 11-09) outcome not verified |
| — | US-China Busan truce suspensions and USTR Section 301 exclusions | Trade | 2027-01-09 → 01-10 | C US side carried | W47 USTR Federal Register notice, not re-read |
| — | USTR Section 301 proposed-actions comments (per-economy dockets) due | Trade | 2027-01-05 | C-secondary | icpainc.org Section 301 tracker (2026-08-25 page; docket detail not read) |
| — | Section 301 mature-node semiconductors: rate increase on 9903.91.05 | Trade | 2027-06-23 (outside window) | C-secondary | icpainc.org; W47 |
| — | Section 232 semiconductors 25% (effective 2026-01-15) stands | Trade | in force | C | Federal Register 2026-01-20 proclamation |
| GOOGL | Ad-tech case (E.D. Va., Brinkema): remedies decision 2026-09-02 (behavioral only, no AdX divestiture). Search case (D.D.C., Mehta): cross-appeals pending in D.C. Circuit (DOJ cross-appeal reply brief filed 2026-10-29, No. 26-5023); no argument date seen | Antitrust | pending | C (rulings); appeal dates UNRESOLVED | Goodwin Q3 2026 update (2026-10-16); justice.gov |
| V | Visa DOJ debit case fact-discovery deadline | Antitrust | 2027-01-29 | E carried | W47 |
| LYV | Live Nation DOJ/states remedies | Antitrust | ~2027-02 | E carried | W47 |
| WBD | WBD antitrust trial row | Antitrust | 2027-03-02 | carried; likely moot (W47: WBD acquired and delisted 2026-10-06) | W47 |
| — | FTC v. Amazon trial | Antitrust | ~2027-03-29 | E carried, not re-verified (my search returned nothing on it) | W47 |
| BA | FAA 737 MAX 10 cert "by year-end" | Regulatory | 2026 year-end | T carried | W47 |
| DG | CEO transition | Structural | 2027-01-01 | carried | W47 |
| — | Macro rows | see "Macro calendar in C window" below | | | |

### 1A.7 — Restructuring, M&A and structural

| Ticker/Event | Name | Type | Date | Tag | Source |
|---|---|---|---|---|---|
| CRWD·ZS | CrowdStrike to acquire Zscaler: all-stock, EV ~$43.9B, 1.135 CRWD per ZS share (~$260.41, ~34% premium to 11-20 close); CRWD holders ~84.1%; Jay Chaudhry and affiliates (~34% of ZS) signed voting agreements; needs ZS shareholder vote + regulatory approvals | Pending merger | announced 2026-11-23; close "second half of CrowdStrike FY2028" (CRWD FY2028 = Feb 2027 → Jan 2028; i.e. roughly Aug 2027 → Jan 2028). Zscaler employee FAQ (425) says "second half of 2027". No vote date, no HSR filing date found | C (terms, timing guidance) | crowdstrike.com press release 2026-11-23; Zscaler 425 filed 2026-11-23 (sec.gov); CNBC/Reuters 11-23 |
| INSM·SNY | Sanofi to acquire Insmed, $175.00 cash, ~$41.0B; needs >2/3 INSM shareholder vote, HSR and foreign antitrust/FDI clearances; outside date 2027-08-23 (auto-extends to 2027-11-23 and further); close guided 1H 2027 | Pending merger | announced 2026-11-24 (agreement 11-23); close 1H 2027 | C | Sanofi release 2026-11-24 (sanofi.com); Insmed 8-K filed 2026-11-24 (sec.gov). INSM ARIKAYCE sNDA PDUFA 2027-01-28 still listed (see 1B.3) |
| PCRX·VTRS | Viatris–Pacira: **COMPLETED 2026-11-17** (tender expired 11-16 11:59 pm ET, 66.46% tendered, merger closed under DGCL 251(h), ~$1.69B). W47's "close by ~12-31" row is closed | Closed deal | 2026-11-17 | C | Viatris 8-K, sec.gov (000114036126044356) |
| EQT·RRC | EQT/Range all-stock merger (~$13B); votes + regulatory pending; close targeted Q1 2027 | Pending merger | announced 2026-10-26 | C carried; **my search (EQT/Range vote) returned nothing; no vote date found** | W47 |
| MRVL·LITE | Marvell/Lumentum all-stock merger, close 1H 2028 | Pending merger | announced 2026-11-02 | C carried | W47 |
| NVDA | Management/governance: Huang reinstated CEO 11-23 (supersedes W47's "Kress interim CEO"); Colette Kress remains CFO; board chair Harvey Jones | Structural | 2026-11-23 | C | nvidianews.nvidia.com 2026-11-23 |
| — | Anthropic IPO (Nasdaq "ANT") priced 11-18, listed 11-19, closed 11-20 | Closed | 2026-11-20 | C carried | W47 |
| AMD | World Labs (~$8.2B) acquisition close; Taalas $2.9B | Pending | ~end 2026 | E carried | W47 |
| AKAM, GEV, SGRY, ADT, PTC·Schneider, OPCH, ON·SYNA, UBER/ezCater, CMG·SBUX, ORCL/OpenAI, CVX·HESM, WDAY, CAT Fabick, TECK, CTVA Vylor spin | W47 carried items | various | various | carried unchanged, not re-verified | W47 |
| — | S&P 500 rebalance 12-21 (see 1A.4) | Index | 2026-12-21 | C-secondary | stocktitan.net |
| — | S&P Q1 rebalance | Index | 2027-03-19 | E carried | W47 |

### 1A.8 — Universe rails (carried, dated)

Carried unchanged from W47, not re-measured by this fragment (no FMP, no IBKR, no BigQuery): market-cap rail (Nasdaq `marketCap` field in the earnings pull; prior direct measurements 2026-10-04 and 2026-10-09, 0 FAIL); liquidity rail (30-day ADV >= $10M, last measured 2026-10-04, 61 of 61 cleared, lowest VRTX $222.0M; now 63 days old). Event-side rail note for this fragment: PDUFA/investor-day rows have no cap or ADV measurement; tickers outside the earnings pull (NVMI, CACI, CAG, PYPD, NUVB, IBRX, SVRA, DYN) are UNMEASURED for cap and ADV.

### 1A.9 — Rows struck, rejected or corrected this cycle (earnings only)

1. ~~All W47 forward rows dated 11-23 -> 12-04~~ — elapsed; moved to "Printed since the last W1" (occurrence of non-queue prints not researched).
2. **CRWD W47 (C) 12-01 -> printed 11-23** (issuer release dated 2026-11-23). W47 date superseded.
3. **JNJ: Nasdaq 2027-01-20 struck -> 2027-01-26 (C)** (issuer notice 2026-08-31; FMP agrees).
4. **GS: Nasdaq 01-21 -> 01-19 (C)**, **MS: Nasdaq 01-21 -> 01-14 (C)**, **C and WFC: Nasdaq 01-13 -> 01-14 (C)**. BAC 01-15 and JPM 01-14 (C) agree with Nasdaq.
5. **HEI / HEI.A: Nasdaq 12-17 -> 12-15 AMC (C-secondary)** (issuer notice 2026-12-01 via accessnewswire copy).
6. **LEN / LEN.B: Nasdaq 12-16 AMC agrees** (issuer release 2026-12-02; call is 12-17). **TOL 12-07 AMC agrees** (call 12-08).
7. **Nasdaq timing/date moves vs W47 (E)**: MU Nasdaq now 12-17 (agrees with issuer; W47 had 12-16); JBL, GIS now match issuers; ORCL stays Nasdaq 12-14 = issuer FAQ 12-14.
8. **ORCL residual unchanged:** the issuer FAQ page says 2026-12-14 but is undated; no dated Oracle press release found. A secondary page (stockeyes.com/events, 2026-12-03) attributes 12-14 to the Q1 FY27 call; that is consistent but not an independent issuer notice.
9. FMP: DAL 01-13 -> 01-12, ETSY 02-18 -> 02-25; FDX and FUBO still double-listed (T). UNH 01-20 (FMP) vs 01-26 (vendor projection) unresolved (T).
10. Nasdaq "SPCX" (01-19, $1,884B) is Nasdaq-only, not verified; not carried.

### 1A.10 — Names with NO firm forward earnings date

**Newly (C) this run (A-queue, forward):** AVGO 12-09 (re-read, issuer release 2026-11-09), ADBE 12-09 (Adobe IR calendar), ORCL 12-14 (issuer FAQ, undated page), JPM 2027-01-14 (issuer release 2025-05-21; Q4 2026 unchanged by the 10-27 update). MU 12-17 (C) carried from the 2026-11-19 issuer release (not re-read). Carried (C): GEV 2027-01-27, MRK 2027-02-02, JPM Q1 2027-04-13, NTAP targets 03-04 / 06-03.

**A-queue names with only an (E) or conflicted date inside the C window (0).** ORCL's residual is the undated FAQ page (above).

**Printed since the last W1 (8):** HPE, CRWD, DELL, MRVL, OKTA, NTAP, CRM, SNOW — next prints undated for CRWD, CRM, SNOW, OKTA, MRVL, HPE, DELL (not searched); NTAP (C) target 2027-03-04. Printed earlier (W47): NVDA (next (E) 02-24, FMP), HD, PANW, TGT (next (E) 03-02, FMP), WMT (next (E) 02-18, FMP), INTU: HD, PANW, INTU none found.

**A-queue names with no Nasdaq forward date inside the C window: 42 (the 34 listed in 1A.0 plus the 8 that printed).** **No date at all found: COP, NBIS, TTWO.** (E)-only tails for the rest are in 1A.2.

### 1A.11 — Liquidity rail (30-day ADV >= $10M), carried

CARRIED unchanged from the 2026-10-04 measurement (IBKR regular-session daily bars, 2026-08-21 -> 2026-10-02): 61 of 61 cleared; lowest VRTX $222.0M (about 22x the floor). NOT re-measured by this part (now 63 days old). Names beyond that list are UNMEASURED for ADV; >= $10M INFERRED for large caps.

## PART 1B — Strategy C universe, 45-day window (2026-12-06 → 2027-01-20)

COMPLETENESS CAVEAT (sub-agent, 12 Parallel calls; budget ~20, not exhausted). Minimum checks only, per the fleet-blackout rule (2026-11-25 to 12-05). Rows marked "carried" were not re-read this run. Tags: C confirmed, E estimated, T tentative, (C-secondary) = company/agency text seen only through a quoting page. No FMP calls, no BigQuery.

### 1B.1 — FOMC

| Event | Meeting | Date / release | In C window (2026-12-06 → 2027-01-20) | Tag | Source |
|---|---|---|---|---|---|
| FOMC decision + statement 2:00 pm ET, SEP/dot plot; press conference 2:30 pm ET | 2026-12-08/09 (SEP meeting; "December 8-9*") | **Wed 2026-12-09** | YES (day 3) | C | federalreserve.gov/monetarypolicy/fomccalendars.htm (page "Last Update: November 18, 2026", acquired 2026-12-06; "* Meeting associated with a Summary of Economic Projections"); federalreserve.gov/newsevents/2026-december.htm ("FOMC Meeting, Two-day meeting, December 8-9"; "FOMC Press Conference 2:30 p.m., 9") |
| FOMC minutes (Dec 8-9) | — | **Wed 2026-12-30, 2:00 pm ET** | YES (day 24) | C | federalreserve.gov/newsevents/2026-december.htm ("FOMC Minutes, Meeting of December 8-9 ... 30 ... 2:00 p.m."); fomccalendars page states minutes are released three weeks after the decision |
| FOMC | 2027-01-26/27 | decision 2027-01-27 | No (window ends 01-20) | C-tentative carried (the fomccalendars excerpt acquired this run did not display the 2027 meeting dates; "each meeting date is tentative until confirmed at the meeting immediately preceding it") | W47 |
| FOMC | 2027-03-16/17 (SEP) | 2027-03-17 | No | C-tentative carried | W47 |
| FOMC | 2027-04-27/28; 06-08/09 | 2027-04-28; 2027-06-09 | No | C-tentative carried | W47 |

Δ vs W47: no change to 12-08/09 meeting or the 12-30 minutes date. Oct minutes were released 2026-11-18 (federalreserve.gov calendar page). Note from fomccalendars page: a two-day meeting is scheduled for 2028-01-25/26.

### 1B.2 — Earnings inside the C window: company-IR-confirmed subset

Window 2026-12-07 -> 2027-01-20 (Nasdaq 139 forward rows >= $2B; effective 141 after issuer corrections). Names >= ~$10B and every A-queue name with a C-window date were searched on issuer pages (Parallel, excerpts seen), subject to the 9-call budget; names not reachable inside the budget remain (E) below. **Struck (printed before the window):** all 11-23 -> 12-04 rows (see "Printed since the last W1").

**Company-IR confirmed (C)**

| Date | Ticker | Timing | Mcap ($B) | Confirmation (source, date) | Δ vs W47 / Nasdaq |
|---|---|---|---|---|---|
| 2026-12-07 | TOL | after close; call 12-08 8:30 am ET | 13 | investors.tollbrothers.com release 2026-11-10 | Nasdaq agrees |
| 2026-12-08 | SNPS | after close; call 2:00 pm PT | 82 | investor.synopsys.com release 2026-11-05 | agrees |
| 2026-12-08 | AZO | before open; call 10:00 am ET | 51 | about.autozone.com release 2026-11-11 | agrees |
| 2026-12-09 | AVGO [A] | after close; call 2:00 pm PT | 1,643 | investors.broadcom.com release 2026-11-09 | agrees |
| 2026-12-09 | ADBE [A] | after close; call 2:00 pm PT | 85 | adobe.com/investor-relations/calendar.html (undated) | agrees (FMP too) |
| 2026-12-10 | COST | results 1:15 pm PT; call 2:00 pm PT | 485 | investor.costco.com event pages (undated) | agrees (FMP too) |
| 2026-12-10 | CIEN | before open; 8:30 am ET | 42 | ciena.com release 2026-11-12 | (E) -> (C) |
| 2026-12-14 | ORCL [A] | after close (Nasdaq) | 326 | oracle.com IR FAQ (undated) | no dated release |
| 2026-12-15 | HEI, HEI.A | after close; call 12-16 9:00 am ET | 51 | HEICO notice 2026-12-01 (accessnewswire copy) (C-secondary) | **Nasdaq 12-17 wrong** |
| 2026-12-16 | JBL | before open; 8:30 am ET | 27 | investors.jabil.com release 2026-12-02 | (E) -> (C) |
| 2026-12-16 | LEN, LEN.B | after close; call 12-17 11:00 am ET | 19 | investors.lennar.com release 2026-12-02 | (E) -> (C); W47 had 12-15 |
| 2026-12-17 | MU [A] | call 2:30 pm MT | 862 | investors.micron.com release 2026-11-19 (carried) | Nasdaq now agrees |
| 2026-12-17 | ACN | before the 8:00 am ET call | 167 | newsroom.accenture.com 2026-12-01 | (E) -> (C) |
| 2026-12-17 | CTAS | webcast 10:00 am ET | 87 | cintas.com 2026-12-03 | (E) -> (C) |
| 2026-12-17 | NKE | after close ~1:15 pm PT; call 2:00 pm PT | 54 | investors.nike.com release 2026-11-20 | (E) -> (C) |
| 2026-12-17 | GIS | morning release | 18 | investors.generalmills.com release 2026-11-19 | (E) -> (C) |
| 2026-12-18 | DRI | before open; 8:30 am ET | 28 | investor.darden.com release 2026-11-18 | (E) -> (C) |
| 2027-01-14 | JPM [A] | ~6:45 am ET; call 8:30 am ET | 852 | jpmorganchase.com release 2025-05-21 (10-27 update left it unchanged) | agrees |
| 2027-01-14 | C | ~8 am ET; call 11:00 am ET | 195 | citigroup.com IR events page | **Nasdaq 01-13 wrong** |
| 2027-01-14 | WFC | ~7:00 am ET; call 10:00 am ET | 243 | wellsfargo.com IR quarterly earnings | **Nasdaq 01-13 wrong** |
| 2027-01-14 | MS | ~7:30 am ET; call 9:30 am ET | 272 | morganstanley.com release 2026-02-19 | **Nasdaq 01-21 wrong** |
| 2027-01-15 | BAC | ~6:45 am ET; call 8:30 am ET | 328 | newsroom.bankofamerica.com release 2026-03-19 | agrees |
| 2027-01-19 | GS | ~7:30 am ET; call 9:30 am ET | 243 | goldmansachs.com release 2025-12-18 | **Nasdaq 01-21 wrong** |
| (2027-01-26) | JNJ | ~6:45 am ET | 636 | investor.jnj.com release 2026-08-31 | **Nasdaq 01-20 wrong; outside C window** |

**Vendor-only (E) inside the window, >= $10B and not searched or not found:** BHP 12-08 (192; FPI), CASY 12-08 AMC (26), SUNB 12-08 BMO (35), SAIL 12-08 BMO (16), GME 12-08 (13), LULU 12-08 AMC (11), NDSN 12-15 AMC (19), TTC 12-16 BMO (10), PAYX 12-18 (41; Nasdaq 12-18, no issuer notice read), CCL 12-18 (40; FMP + Nasdaq agree, no issuer notice read), KEP 12-17 (13), FDS 12-17 BMO (11), STZ 2027-01-06 (24), BNY 01-12 (100), DAL 01-12 (55; FMP agrees), INFY 01-13 (52), SNX 01-14 (19), RPM 01-14 (14), HDB 01-15 (144), IBN 01-15 (131), USB 01-15 (89), PNC 01-15 (85), STT 01-15 (45), NFLX 01-19 (245; FMP agrees), MMM 01-19 (99), FAST 01-19 (62), FITB 01-19 (45), DHI 01-19 (39), UAL 01-19 (35; FMP agrees), IBKR 01-19 (35), SCHW 01-20 (156), PLD 01-20 (122), TRV 01-20 (82), KMI 01-20 (74), TEL 01-20 (62), TFC 01-20 (56), UNH 01-20 (T; see 1A.1). The Canadian banks and large non-US issuers are foreign private issuers announcing on issuer pages not searched here.

**Dates that moved vs W47 / vs vendors this run:** CRWD 12-01 -> printed 11-23 (issuer); JNJ Nasdaq 01-20 -> 01-26; C, WFC Nasdaq 01-13 -> 01-14; MS Nasdaq 01-21 -> 01-14; GS Nasdaq 01-21 -> 01-19; HEI 12-17 -> 12-15; LEN W47 12-15 -> 12-16; MU Nasdaq 12-16 -> 12-17; DAL FMP 01-13 -> 01-12; ETSY FMP 02-18 -> 02-25. Still unconfirmed: UNH, PAYX, CCL, NFLX, DAL, UAL, BNY, and the rest of the vendor-only list.

**Completeness caveat:** 9 of about 20 budgeted Parallel calls were used; no web_fetch was made. In calls 4, 7 and 8 the tool ran only the first 5 of 6 queries (see header). Outcomes for non-queue printers were deliberately not researched.
### 1B.3 — FDA PDUFA dates in window (2026-12-06 → 2027-01-20)

Rule (FDA LIMB): sponsor and status resolved against the FDA's own page/letter or the sponsor's release before naming either; any row seen only on an aggregator calendar, or whose sponsor text was not opened, is marked UNRESOLVED or (C-secondary). Coverage: 3 search calls on PDUFA outcomes/new dates plus 1 on Vertex/Exelixis/Savara; a floor, not a census.

**Outcomes of PDUFAs carried from W47 that fell 2026-11-23 → 2026-12-05 (minimum check)**

| Date (W47) | Ticker | Item | Outcome | Source |
|---|---|---|---|---|
| 2026-11-22 | SVRA | Savara molgramostim BLA (aPAP) | **No action; FDA told Savara 11-20 it will not meet the date; review ongoing; no revised date.** pdufa.bio (aggregator, updated 12-02) shows no decision on record as of 12-02. No later Savara release found | investors.savarapharma.com release 2026-11-20 |
| 2026-11-27 | BBIO | BridgeBio BBP-418 (Welgemda, ribitol) NDA, LGMD2I/R9 | **Approved (traditional approval) 2026-11-23**; Rare Pediatric Disease PRV issued | BridgeBio 8-K Ex. 99.1 filed 2026-11-23 (sec.gov) |
| 2026-11-27 | GSK (ADR) / Nuvalent | Neladalkib (Nelkarmi) NDA, previously treated ALK+ NSCLC | **Accelerated approval 2026-11-17** (10 days early). **Sponsor per FDA page is Nuvalent, Inc.**; W47's "GSK (ADR), Nuvalent acquired by GSK" sponsor attribution is UNRESOLVED against a primary source (FDA page names Nuvalent only; no GSK/Nuvalent deal text read this run) | fda.gov/drugs/cancer-approvals/oncology-cancerhematologic-malignancies-approval-notifications (row dated 11/17/2026); targetedonc.com 12-01 |
| 2026-11-28 | PYPD | PolyPid D-PLEX100 (Bacfenssi) NDA | **Approved 2026-11-24 per biofrontierdaily.com (aggregator) only; FDA/PolyPid text not opened — UNRESOLVED against a primary source.** Cap likely < $2B | biofrontierdaily.com/fda-tracker.html |
| 2026-11-30 | VRTX | Povetacicept BLA (accelerated, IgAN) | **Extended: FDA informed Vertex 11-24 of a major-amendment classification; new target action date "no later than 2027-02-28"** | Vertex release 2026-11-25 (news.vrtx.com) |
| 2026-11-30 | COGT | Bezuclastinib (Ekitna) + sunitinib, GIST | **Approved 2026-11-24** (six days early) | fda.gov oncology approval notice 2026-11-24; NDA 221283 approval letter (accessdata.fda.gov) |
| 2026-11-30 | RHHBY | Giredestrant (Wilserdly) adjuvant, ER+/HER2- early BC | **Approved 2026-11-23** (one week early) | fda.gov notice 2026-11-23; Genentech release 2026-11-23 |
| 2026-12-18 | RHHBY | Giredestrant + everolimus NDA (W47 row, 12-18) | **Already approved 2026-11-16** (NDA 220791 approval letter; FDA notice). Row struck: 12-18 is not a live date | accessdata.fda.gov 220791s000lbl.pdf; fda.gov notice 2026-11-16 |
| 2026-12-05 | VRTX | Journavx sNDA | UNRESOLVED: no source found (a Journavx postoperative-pain supplement S-009 was approved 2026-01-23 per FDA letter; this is a different, undated item). Carried row dropped from dated list | accessdata.fda.gov 219209Orig1s009ltr.pdf |
| 2026-12-03 | EXEL | Zanzalintinib + atezolizumab mCRC | Not a Dec 3 date: FDA extended review 09-10 to **2027-03-03** (W47 already carried 03-03). Aggregators (nidhi-bhai, visionlifesciences) still show stale 12-03 | Exelixis 8-K 2026-09-10 (sec.gov); Q3 release 2026-10-29 |

**Live PDUFA dates in window (2026-12-06 → 2027-01-20)**

| Date | Ticker | Sponsor / drug / indication | Tag | Source / resolution |
|---|---|---|---|---|
| 2026-12-12 (Sat) | VNDA (partner ANAB) | Vanda, Quimilza (imsidolimab) BLA, generalized pustular psoriasis | C-secondary (sponsor text quoted by aggregators; AnaptysBio 10-Q filed 11-12 per arca; Vanda release 10-28 per W47) | vigi-eye.com, arca.inc, biopharmatranscript.com quote the Vanda/ANAB filings. Primary Vanda text not opened this run |
| 2026-12-17 (Thu) | CORT | Corcept, relacorilant NDA resubmission, Cushing's/hypercortisolism | C-secondary | Corcept 8-K 2026-11-03 per vigi-eye/arca quoting "Prescription Drug User Fee Act (PDUFA) date of December 17, 2026" |
| 2026-12-18 | — | Deciphera/Ono tirabrutinib NDA, R/R PCNSL | C-secondary carried; not US-listed | lifebulletin.io (2026-11-30, aggregator) |
| 2026-12-18 / 12-19 | CAMX / HNSA | Camurus CAM2029 (Oclaiz) NDA resubmission / Hansa imlifidase BLA | E carried; not US-listed | lifebulletin.io |
| 2026-12-22 (Tue) | MLYS | Mineralys, lorundrostat NDA, hypertension | C | Mineralys Q3 release 2026-11-04 (text quoted by vigi-eye/nidhi-bhai: "PDUFA target date of December 22, 2026") |
| 2026-12-23 (Wed) | GILD / ACLX | Gilead and Arcellx, anito-cel BLA, 4L+ RRMM | C | Gilead 8-K 2026-05-07 and Arcellx filing 2026-02-23 (quoted by vigi-eye/nidhi-bhai) |
| 2026-12-27 (Sun) | PRAX | Praxis, relutrigine NDA (extended from 09-27), SCN2A/SCN8A DEE | C | Praxis 10-Q 2026-11-09 and release 2026-11-12 (quoted by nidhi-bhai/pharmawire) |
| 2026-12-27 (Sun) | VTRS | Viatris, MR-107A-02 (fast-acting meloxicam) NDA, acute pain | C-secondary | Viatris filing 2026-08-06 quoted by nidhi-bhai/vigi-eye |
| 2026-12-30 (Wed) | COGT | Cogent, bezuclastinib NDA, NonAdvSM | C-secondary | Cogent 8-K quoted by biopharmatranscript/arca. Note: the GIST NDA (221283) was approved 11-24; this NonAdvSM date is a separate application |
| 2026-12-30 | — | Saol SL1009 NDA resubmission (private) | E carried | lifebulletin.io |
| 2026-12 (no day) | NVO (ADR) / RHHBY | CagriSema (Q4 2026, "decision expected this quarter") / Gazyva SLE | E; no day; ADRs | biofrontierdaily.com; pdufa.bio (aggregators) |
| 2027-01-04 | NUVB | Nuvation Bio IBTROZI sNDA | **UNRESOLVED**: arca cites Nuvation 8-K filed 2026-11-04 with this date, but pdufa.bio (aggregator) shows "FDA action Sep 16, 2026, Approved". Neither company nor FDA text opened. Treat as possibly moot | arca.inc; pdufa.bio/calendar/2027/january |
| 2027-01-06 | IBRX | ImmunityBio ANKTIVA + BCG sNDA (papillary NMIBC) | **UNRESOLVED**: company 8-K (filed 2026-08-04, via vigi-eye) states 01-06; pdufa.bio (aggregator) shows "FDA action Oct 14, 2026, Approved". Neither primary opened. Treat as possibly moot | vigi-eye.com; pdufa.bio |
| 2027-01-10 vs 2027-01-20 | RHHBY | Genentech/Roche Enspryng (satralizumab) MOGAD sBLA | **UNRESOLVED date conflict**: pdufa.bio says 2027-01-10; W47 carried 2027-01-20 from checkrare.com. Genentech's 2026-09-09 release not opened. Both inside window | pdufa.bio/fda-this-month; W47 |
| 2027-01-21 (just outside window) | DYN | Dyne z-rostudirsen BLA, DMD exon 51 (priority, accelerated approval) | C | Dyne Q3 release 2026-11-05 (quoted by vigi-eye, biopharmatranscript) |

After window, carried: INSM ARIKAYCE sNDA 2027-01-28 (Insmed 10-Q 2026-10-29 via vigi-eye; note Sanofi–Insmed deal pending); PRAX ulixacaltamide 2027-01-29 (Praxis 10-Q); PHAR Joenja 2027-01-30; AGIO mitapivat 2027-02-01; BBIO infigratinib 2027-02-04; VRTX povetacicept <= 2027-02-28; BMRN VOXZOGO 2027-02-28; SRPT 2027-02-28; EXEL 2027-03-03; INTELLIA lonvo-z "by 2027-03-10" (Nature News via biofrontier); UNCY 2027-03-25; HRMY 2027-04-01; Immunome varegacestat 2027-04-28; Pharvaris deucrictibant 2027-04-23; Axsome AXS-12 2027-05-01; BBIO encaleret 2027-05-08 (aggregators; not re-verified).

Also seen: Enlivex Allocetra FDA advisory committee 2026-12-08 (fdascan.com, aggregator only; not a PDUFA; UNRESOLVED).

### Macro calendar in C window (2026-12-06 → 2027-01-20)

8:30 am ET unless noted. BLS dates read on bls.gov schedule pages (acquired 2026-12-06); BEA December dates read on bea.gov/news/schedule; BEA 2027 dates NOT displayed by the page returned this run (carried).

| Date | Release / event | Tag | Source |
|---|---|---|---|
| 12-08 | U.S. International Trade in Goods and Services (Oct) | C | bea.gov/news/schedule |
| 12-08/09 | FOMC (decision, SEP 12-09 2:00 pm ET; press conference 2:30 pm ET) | C | federalreserve.gov (see 1B.1) |
| 12-10 | CPI (Nov); Real Earnings | C | bls.gov/schedule/news_release/cpi.htm: "November 2026 / Dec. 10, 2026 / 08:30 AM" |
| 12-10 | BEA state personal consumption/income (2025) | C (not relevant) | bea.gov |
| 12-11 | Government funding CR expiry, 11:59 pm ET | C | congress.gov (see 1A.6) |
| 12-15 | PPI (Nov) | C-secondary carried (BLS Dec page returned only navigation; date not displayed) | W47 |
| 12-16 | Retail Sales (Nov); Industrial Production G.17 9:15 am | C-secondary carried | W47 |
| 12-18 | U.S. International Transactions, Q3 | C | bea.gov |
| 12-23 | GDP (Third Estimate), Industries, Corporate Profits, State GDP, Q3 2026 | C | bea.gov/news/schedule |
| 12-23 | Personal Income and Outlays (Nov) incl. PCE | C | bea.gov/news/schedule |
| 12-30 | FOMC minutes (Dec 8-9), 2:00 pm ET | C | federalreserve.gov |
| 2027-01-05 | JOLTS (Nov), 10:00 am | C | bls.gov/schedule/2027/01_sched.htm (Δ was C-secondary) |
| 2027-01-07 | U.S. International Trade (Nov) | C carried | W47 (bea.gov 2027) |
| 2027-01-08 | Employment Situation (Dec) | C | bls.gov empsit schedule table: "December 2026 / Jan. 08, 2027 / 08:30 AM" |
| 2027-01-13 | CPI (Dec); Real Earnings | C | bls.gov cpi schedule and Jan 2027 page |
| 2027-01-14 | PPI (Dec) | C | bls.gov/schedule/2027/01_sched.htm |
| 2027-01-15 | Import and Export Price Indexes (Dec) | C | same |
| 2027-01-18 | MLK Day, markets closed | C | same (federal holiday) |
| 2027-01-20 | Usual Weekly Earnings Q4, 10:00 am (context only) | C | same |
| after window | FOMC decision 01-27 (C-tentative); GDP Advance Q4 + Personal Income and Outlays (Dec) 01-28 (C carried, bea.gov 2027 schedule not re-read); ECI Q4 01-29 (C, bls.gov); State employment 01-26 | | |

Printed before the window (resolved): PCE (Oct) and GDP 2nd est. Q3 on 11-25; JOLTS (Oct) 12-01 (not re-checked); Employment Situation (Nov) 12-04 (see 1A.6). Beige Book: next release date not found this run (UNRESOLVED; not a C qualifying event).

## PART 2A — Strategy A ranked shortlist (2026-W49)

### The A-queue census — the PINNED query, run verbatim

`SELECT * FROM state.open_queue WHERE strategy = 'A'` -> **47 rows** (MEASURED by the orchestrator 2026-12-06; delta 0 vs the 47 of W47): AAPL, ADBE, AKAM, AMAT, AMD, AMZN, ANET, AVGO, CAT, CEG, COP, CRM, CRWD, CSCO, CVX, DDOG, DELL, FSLR, GEV, GOOGL, HD, HPE, IBM, INTC, INTU, JPM, LLY, META, MRK, MRVL, MSFT, MU, NBIS, NOW, NTAP, NVDA, OKTA, ORCL, PANW, QCOM, SMCI, SNOW, TGT, TTWO, VRTX, WMT, XOM. Hand count of that list is 47, matching the query; the query wins in any case. Every "QUEUED" / "NEW" mark below is tested against this list. Reconciliation: the ranked set is the same 50 admissible names as W47 (40 QUEUED, 10 NEW: ETN, LRCX, PLTR, UBER, SHOP, DIS, MRNA, GE, SNDK, RDDT) plus 8 DIRECTION-INADMISSIBLE names (4 QUEUED: ADBE, HD, WMT, AKAM; 4 NEW/not queued: DAL, CCL, UAL, AAL). Three census members are not ranked: IBM, MRK, NOW (unchanged from W47; no evidence read for them this run). Net: **58 carried = 50 ranked admissible + 8 inadmissible; 44 of the 58 are on the census (40 + 4) and 14 are not (10 admissible NEW + 4 inadmissible not queued).**

Open positions (orchestrator-measured, state.current_positions): **no A and no C position.** B: EXPE, ARQT, SYY, RVMD, MTRN, MCY, SM, IRTC, RELY, DDOG, ANDE, ECG, ROK, NRIX. D: AMZN, GOOGL, ISRG, DIS, TSM, RTX, UBER, GEV. **DDOG is an open Strategy B position and is also on the A queue and in this ranking: A and B may not hold the same name under any circumstance (strategy/03_strategy_a.md), so DDOG cannot convert to an A entry while the B lot is open (flagged on its row and in the handoff).** Strategy C NAV $18.55, nothing deployed; that is C's concern, not this ranking's.

### STEP 1 — the GATE DATE, re-derived from scratch, with the arithmetic shown

**DERIVED GATE DATE = 2026-12-06** (orchestrator-measured; Rev 52 STEP 1, earliest of (a), (b), (c)).

**Router state read first.** A's `STRATEGY_ACTIVATION` reads **DO-NOT-ACTIVATE** (`state.current_regime`, 2026-11-04), so CATALYST-GATE MODE is live, not inert. A is LONG-ONLY (`strategy/03_strategy_a.md`: "Long-only (no short positions in A - short is B's territory)"). C reads HYBRID ACTIVATE (FOMC-only); B, D, E DO-NOT-ACTIVATE.

- **(a) Next scheduled M1a/M1b re-score.** Completed `M1a` = **0**, `M1b` = **0** in December; the first trading day of December (2026-12-01) has passed with the catch-up still pending, so (a) = today, **2026-12-06** (fail-open: the re-score is owed now).
- **(b) Open `PENDING_REGIME_REFRESH` `regime-refresh` items:** **none** -> does not apply.
- **(c) REFRESH REQUEST (D2a Step 0, verbatim query)** returned **1 row**: `measured_trigger` = `geopolitical_qualifying_event`, `trigger_run_start` = 2026-11-23, logged 2026-11-24 22:5x Z, with (b) empty -> (c) = D2a's next run = **2026-12-06** (Sun 16:40 MT).
- **GATE DATE = earliest(2026-12-06, n/a, 2026-12-06) = 2026-12-06.** Delta vs W47 (gate 2026-12-01): the gate moved forward 5 days because the 12-01 re-score was missed in the fleet blackout (2026-11-25..2026-12-05) and a qualifying-event refresh request (11-23) is still pending. No input was unavailable. **Consequence: the gate is today, so no forward-dated candidate can fall strictly before it: SPENT-BY-GATE count = 0 and every candidate is GATE-SURVIVING with full (a)-(e).** The three W47 SPENT names (HPE 11-23, DELL 11-24, VRTX 11-30) are re-opened for ranking; VRTX's catalyst has also moved (below).

### STEP 2 — the DIRECTION ADMISSIBILITY rail (run before ranking and before gate classification)

Evidence: orchestrator D1 records 11-22..11-24 (`events.decision_log`), IBKR regular-session daily bars through 2026-12-04, and 7 Parallel web_search calls this run (issuer releases, SEC filings, Reuters/CNBC/Axios/Bloomberg wire text, Federal Register). **D1 was offline for sessions 2026-11-25 -> 2026-12-04**; the gap was closed only by the minimum dated-catalyst checks listed in the narrative, not by a news scan.

- **Eight names stay DIRECTION-INADMISSIBLE** (ADBE, HD, WMT, AKAM, DAL, CCL, UAL, AAL). None is reversed and none enters the top-10. No fresh bearish evidence was read this run for any of them (no document chase); ADBE's 2026-12-09 print is the one dated item. The 12-02 Salesforce guide (Q4 revenue growth 8-10%, cRPO growth slowing to about 9%) is supportive of the carried ADBE seat-based-software-disruption thesis (INFERRED read-through, not an Adobe document).
- **NVDA moves to DIRECTION UNRESOLVED.** W47 ranked it bullish and wrote that "fresh disclosure of accounting issues would invalidate the thesis". That disclosure arrived: Form 12b-25 (filed 2026-12-04) states material weaknesses in ICFR, that management's and PwC's ICFR conclusions as of 2026-01-25 and management's disclosure-controls conclusions for the FY26 10-K and the Q1/Q2 10-Qs "should no longer be relied upon", a review of controlled-product shipments in Taiwan, and a late FQ3 10-Q now due 2026-12-09. No misstatement of past statements is asserted. The demand evidence is unchanged, so the long case is not refuted, but a pre-catalyst long cannot size an open-ended accounting and export-control event. Ineligible for the top-10.
- **TGT and AMAT stay DIRECTION UNRESOLVED** (no new evidence read). Ineligible for the top-10.
- **No new bearish names added.** 12-04 was a beta/AI-financing selloff (S&P -1.47%, chips and neoclouds worst); applying "everything fell" as bearish would be a category error for a long-only rail.

### STEP 3 — classification and counts

Gate date **2026-12-06**. SPENT-BY-GATE iff the dated catalyst is strictly before 2026-12-06 and nothing relevant is dated on/after it.

**58 carried: 50 ranked admissible (NVDA, TGT, AMAT direction-unresolved, so 47 top-10-eligible) + 8 DIRECTION-INADMISSIBLE. 0 SPENT-BY-GATE, 58 GATE-SURVIVING.**

- **Catalysts that fired in the D1 gap or this week (MEASURED, minimum check):** MRVL, NTAP, OKTA printed 12-01; CRM, SNOW 12-02; Huang House interview 12-01 and Senate Banking hearing 12-03; FSLR Section 232 effective 12-04; VRTX PDUFA 11-30 NOT decided (extended); DELL 11-24 and HPE 11-23 per D1; CRWD 11-23 print plus Zscaler deal. These are consumed; each is re-dated to its next item below.
- **Date moves vs W47 (delta):** VRTX 2026-11-30 -> **no later than 2027-02-28 (C)** (FDA major-amendment extension, Vertex release 2026-11-25); NVDA live item 12-01 -> **2026-12-09 (T, 10-Q extension deadline)**; FSLR 12-04 -> **2026-12-07 (T, Commerce/BIS notice FR Doc 2026-24712 publication)**; MRVL, CRWD, NTAP, OKTA, CRM, SNOW, HPE, DELL -> undated (next prints late Jan/Feb/Mar by pattern, INFERRED). AVGO 12-09 (C), ORCL 12-14 (E/C see row), MU 12-17 (C) unchanged.
- **Nearest dated items after the gate:** FOMC 2026-12-09 (CME FedWatch about 92.6-95.6% for a quarter-point hike; macro), AVGO and ADBE 12-09, NVDA 10-Q due 12-09, COST 12-10, ORCL 12-14, MU and NKE 12-17, CCL 12-18; dead zone of confirmed earnings 12-19 -> 01-10 (FMP terminal row CCL 12-18; standing plan-tier constraint, not re-alerted).
- **Dropped / new intake:** none (same 50 admissible names as W47).
- **Undated survivors (fail-open): 25** (MRVL, SNOW, CRWD, CRM, TTWO, NTAP, OKTA, HPE, DELL, PANW, INTU, CEG, NBIS, LRCX, ETN, QCOM, LLY, DDOG, CAT, GEV, SNDK, RDDT, AMAT, HD, AKAM). No date was fabricated; next dates are late-January to March by pattern, INFERRED.

### Week narrative (MEASURED facts with sources; inferences labelled)

Window 2026-11-23 -> 2026-12-04. W1 2026-11-29 did not run (fleet blackout); this section therefore spans two weeks.

- **MEASURED. Tape.** S&P 500 6,910.39 (11-20) -> 7,237.17 (11-23) -> 7,202.45 (11-24) (orchestrator/D1) -> **7,297.07 on 12-04** (-1.47% that day; week -0.01%; 6.67% below the 10-06 record 7,818.93), Nasdaq Composite 24,186.78 (-2.37% on 12-04), Dow 50,760.79, VIX 21.67 on 12-04 (26.36 on 11-24), 10-year 5.02% (CNBC; portfolio-terminal.com 12-04 close page). IBKR SPY 689.81 (11-20) -> 718.78 (11-24) -> 728.08 (12-04): +5.5% since the 11-20 low. The correction of W47 was largely retraced; the damage that remains is concentrated in AI-financing names.
- **MEASURED. Macro.** November payrolls **-6,000** vs +86,000 expected (BLS via CNBC/StockTitan 12-04); unemployment 4.0%. FOMC **2026-12-09** (Chair Warsh press conference 2:30 pm ET): CME FedWatch 95.6% for a 25 bp hike to 4.00-4.25% after the 12-04 session; Waller said 50 bp is "probably necessary" (Chase 12-02); Oct core CPI +3.7% annualised over three months; November CPI 12-10; government funding lapses 12-11 (shutdown odds about 16% per a week-ahead piece, secondary).
- **MEASURED. 12-04 AI-financing selloff.** The WSJ (reported 12-03 evening) said OpenAI ended November at about **$50B annualised revenue, flat on September and nearly 20% below its internal Q4 target**, blamed on a muted GPT-6.2 launch; about $750B of compute commitments including about $300B with Oracle (CNBC/Reuters/WSJ 12-04). Wallsti (12-04, secondary): CoreWeave -12.2%, Oracle -9.5%, Arm -10.2%, AMD -8.0%, Broadcom -7.8%, Nvidia -7.8%; IBKR: AVGO 344.08 -> 317.18 (-7.8%), ORCL 107.69 -> 97.52 (-9.4%), MU 761.10 -> 727.08 (-4.5%), MSFT 467.11 -> 450.00 (-3.7%). FT (via secondary): OpenAI cut its raise to up to $20B at a $1.25T valuation from $30B at $1.4T. This is the live counter-evidence for AVGO, ORCL, AMD, MSFT, NBIS and, indirectly, MU and NVDA.
- **MEASURED. NVIDIA governance and filing.** Huang reinstated as CEO 11-23 (D1: NVDA +31.5% that day); **12-01** nearly 11-hour closed-door interview with House Foreign Affairs and China committees (Roll Call, NYT, Reuters: lawmakers called answers evasive, "I don't know"; Huang committed to continue cooperating); **12-03** public Senate Banking hearing (Warren: "demonstrably lied", will seek a DOJ referral, per FinanceFeeds, secondary); **12-04** NT 10-Q with material weaknesses (SEC filing text read, see STEP 2); NVDA closed 138.81 (-7.81%), a further -2% to -4% after hours. IBKR: 125.53 (11-20) -> 165.05 (11-23) -> 155.38 (11-24) -> 150.57 (12-03) -> 138.81. Next print 2027-02-24 (E, FMP).
- **MEASURED. Prints in the D1 gap (issuer/SEC text, secondary for reactions).** MRVL 12-01: revenue $3.155B (+52%, Data Center +75%), non-GAAP EPS $1.11 vs $1.10, expects growth to accelerate in FQ4 with Data Center more than doubling, raised its FY28 revenue outlook again (investor.marvell.com); after-hours reaction -1.5% to -5.4% depending on source. NTAP 12-01: revenue $2.30B (+35%), FY27 revenue guide raised to $8.925-9.175B and non-GAAP EPS $11.10-11.40 (SEC 8-K Ex. 99.1); after hours -2.6% to -3.4%. OKTA 12-01: revenue $834M (+12%), Q4 EPS guide $0.97-0.99 vs LSEG $1.03; after hours -8% to -10%. CRM 12-02: revenue $11.63B (+13%, about +8.8% ex-Informatica per TECHi), Q4 revenue guide $12.14-12.29B vs $12.34B expected, free cash flow -33%; after hours -9% to -11%. SNOW 12-02: product revenue $1.68B (+45%, fourth straight acceleration), FY product guide raised to $6.23B, non-GAAP EPS $0.57 vs $0.60; after hours +7% to +9%. IBKR regular-session closes: SNOW 298.75 (12-02) -> 283.61 (12-03) -> 293.19 (12-04), CRM 192.37 -> 182.88 -> 180.23, MRVL 153.92 -> 161.45 -> 151.91.
- **MEASURED. CRWD.** 11-23 Q3 FY27: revenue $1.583B (+28%), ARR $6.26B, net new ARR $419.2M (+58%), FY27 net-new-ARR growth guide midpoint raised to 45% from 34%, all-stock Zscaler deal (1.135 CRWD per ZS, about $43.9B, close 2H FY28, $1.4B Zscaler termination fee) (CrowdStrike IR, Zacks 12-02). IBKR: 229.44 (11-20) -> 208.97 (11-23, -8.9%) -> 210.86 (11-24) -> 271.62 (12-03, +13.5% that day) -> 267.31 (12-04). **The 12-03 jump is unexplained in the sources read** (INFERRED: a cyber-sector read-through, e.g. SentinelOne's raised outlook that day; not verified).
- **MEASURED. Policy and regulatory dates.** FSLR: the Section 232 polysilicon duty (+15%, UK 10%) and minimum import prices ($0.38/W modules, $0.22/W cells, $21/kg polysilicon, $100/kg ingots/wafers) took effect for goods entered on/after 12:01 am ET **2026-12-04**; CBP issued CSMS 70580692 on 12-03; Commerce/BIS notice (FR Doc 2026-24712, filed 12-02) renumbers the Chapter 99 headings 9903.45.40-.53 and publishes **12-07**; FTA treatment does not exempt (Federal Register 2026-16400; Expeditors 12-04; Falmoran Phase 12-04). VRTX: FDA told Vertex on 11-24 that the povetacicept PDUFA date (11-30) is extended by up to three months to **no later than 2027-02-28** after a late-cycle information request was classed a major amendment; Vertex says it is "confident in the data"; William Blair reads the delay as bodes-well-for-approval, BioSpace notes analysts speculate about safety or manufacturing queries (Vertex release 2026-11-25; Bloomberg 11-27: shares fell about 8%). IBKR VRTX 564.12 (11-25) -> 534.57 (11-27, -5.2%) -> 547.34 (12-04).
- **MEASURED (minor, secondary).** WSJ 12-01: Micron's CEO still expects the memory shortage to persist through 2028; WSJ 12-01: Waymo picks AMD chips; Amazon unveiled Ergo, its first in-house open-weight model (TechCrunch, via WiseView 12-01) during re:Invent. Morgan Stanley made Broadcom its top chip pick on 11-30 and Google is under 40% of its 2027 Broadcom AI estimate (Investing.com via aistockwire 12-03); Ming-Chi Kuo's 11-20 post says Google cut 2027 TPU 8i units by about 1 million (secondary; not whether Anthropic units are in the cut). Broadcom options imply a move of about 10% through 12-11.
- **INFERRED.** The 11-20 -> 11-24 rebound reversed most of the W47 beta damage, so the gaps in W47's top-10 narrowed by 12-04 for MU (+22.3% since 11-20), FSLR, VRTX, SNOW and CRWD; the gaps re-opened on 12-04 only for the OpenAI-exposed names (AVGO, ORCL, MSFT, AMD). A name's drop on 12-04 reflects counterparty exposure to OpenAI's funding, not a change in its own filings.
- **Gaps stated, not filled.** D1 sessions 11-25 -> 12-04 not re-read; DELL's and HPE's 11-23/11-24 outcomes are D1 records carried (HPE -16.3% on 11-24 per D1; DELL not re-read); Anthropic status beyond one WSJ sentence not read; no 10-Q/10-K was read for any ranked name this run; NVDA's 10-Q (due 12-09) not yet filed; TTWO's first official sell-through update not searched for beyond one query (nothing surfaced); no FMP call was made (instruction).

### Price context (IBKR regular-session daily bars via `get_price_history`, MEASURED)

16 names plus SPY priced (the instruction allowed up to 30; the remaining names were left unpriced to hold the call budget, as in W47). Unpriced names carry no price claim below. Closes on 2026-11-20, 2026-11-24 and 2026-12-04.

| Ticker | 11-20 | 11-24 | 12-04 | 11-20 -> 11-24 | 11-24 -> 12-04 | 11-20 -> 12-04 | Note |
|---|---|---|---|---|---|---|---|
| SPY | 689.81 | 718.78 | 728.08 | +4.2% | +1.3% | +5.5% | 12-04 range 725.66-736.20 on 34.8M |
| AVGO | 304.41 | 301.08 | 317.18 | -1.1% | +5.3% | +4.2% | 12-03 344.08; 12-04 -7.8% |
| MU | 594.51 | 629.79 | 727.08 | +5.9% | +15.4% | +22.3% | 12-03 761.10; 12-04 -4.5% |
| FSLR | 137.59 | 148.00 | 149.66 | +7.6% | +1.1% | +8.8% | 12-01 155.66 high close |
| VRTX | 515.02 | 563.92 | 547.34 | +9.5% | -2.9% | +6.3% | 11-27 534.57 on the PDUFA extension |
| ORCL | 101.19 | 109.50 | 97.52 | +8.2% | -10.9% | -3.6% | 12-04 -9.4%, below the 11-20 low close |
| AMD | 424.39 | 413.27 | 451.14 | -2.6% | +9.2% | +6.3% | 12-03 490.43; 12-04 -8.0% |
| GOOGL | 265.29 | 279.05 | 285.39 | +5.2% | +2.3% | +7.6% | 12-01 299.98 high close |
| MSFT | 484.52 | 496.13 | 450.00 | +2.4% | -9.3% | -7.1% | 12-04 -3.7% |
| AMZN | 246.82 | 252.29 | 254.52 | +2.2% | +0.9% | +3.1% | |
| JPM | 310.53 | 317.10 | 317.85 | +2.1% | +0.2% | +2.4% | |
| NVDA | 125.53 | 155.38 | 138.81 | +23.8% | -10.7% | +10.6% | 11-23 165.05; 12-03 150.57; 12-04 -7.8% |
| MRVL | 122.28 | 131.57 | 151.91 | +7.6% | +15.5% | +24.2% | 12-03 161.45 high close |
| SNOW | 254.82 | 271.09 | 293.19 | +6.4% | +8.2% | +15.1% | 12-03 283.61 after a 298.75 close |
| CRM | 180.62 | 193.26 | 180.23 | +7.0% | -6.7% | -0.2% | 12-03 182.88 (-4.9%) after the print |
| CRWD | 229.44 | 210.86 | 267.31 | -8.1% | +26.8% | +16.5% | 11-23 208.97 (-8.9%); 12-03 +13.5% unexplained |
| TTWO | 210.00 | 220.41 | 232.38 | +5.0% | +5.4% | +10.7% | 12-01 240.78 high close |

Two IBKR calls returned errors (a conid I had guessed for ORCL, and one CRM history call: "An error occurred. Please try again later."); both were re-issued once with a resolved conid and succeeded; pacing was held to 2 calls per tool per message and 1 per tool for the next five messages after the error.

### TOP-10 — the actionable tier

**Selection rule (stated for W4).** Only ADMISSIBLE (long), GATE-SURVIVING names with a DATED post-gate catalyst (a dated outer bound or dated governance/regulatory item counts if tagged (T) or (C)); direction-unresolved names (NVDA, TGT, AMAT) are excluded. All ten rows are long. Zero SPENT names (the gate is today). All ten are QUEUED; none is NEW. Rank reflects conviction in a mispricing against intact issuer documents, not momentum. **MRVL, SNOW, CRWD, CRM, TTWO, NTAP, OKTA consumed their catalysts in the D1 gap and are undated, so they sit in 11-20.** **Risk statement for D2:** the whole tier is AI/beta-linked; the regime is DO-NOT-ACTIVATE, a hike is priced for 12-09, payrolls just printed negative, and OpenAI's funding is the open question, so sizing is D2's job, not this ranking's.

**1. AVGO - Broadcom.** (a) Bullish. (b) Issuer notice 2026-11-09 (https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026): FQ4 and FY2026 results Wednesday **2026-12-09** after the close, call 2 pm PT. Guide from the 09-02 release: revenue about $34.8B (+93%), AI semiconductor revenue $21.7B (+236%), adjusted operating margin 66%; consensus $34.90B and EPS $3.83 (TipRanks via aistockwire 12-03, secondary). Management has said AI revenue of $115B in FY27 and $230B in FY28 (S&P 10-29 via W47). Price 304.41 (11-20) -> 317.18 (12-04), but 344.08 -> 317.18 (-7.8%) on 12-04 on the OpenAI revenue report: a one-day gap re-opened against unchanged guidance. Counter-evidence (conviction stays 3, not higher): Broadcom builds custom AI chips for OpenAI (since 10-2025); Ming-Chi Kuo's 11-20 note that Google cut 2027 TPU 8i units by about 1M (secondary); the Anthropic S-1/A-3 discloses up to $42.0B of convertible notes issuable to Broadcom and about $161.2B of lease rent (https://www.sec.gov/Archives/edgar/data/2130357/000162828026074338/anthropicpbc-sx1ax3.htm, carried); options imply about +/-10%. (c) FQ4 **2026-12-09 (C)**. (d) QUEUED; no open position. Same-thesis overlap with MU/MRVL/AMD (AI-capex beta). (e) Top-10, conviction **3**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-09)

**2. MU - Micron.** (a) Bullish. (b) FQ4 release 2026-09-30 (https://investors.micron.com/quarterly-results, carried): revenue $54.2B (+379%), FQ1 guide revenue $61.5B +/-$1.5B, non-GAAP gross margin about 86.25%, EPS $38.15 +/-$1.00. Micron's own notice (2026-11-19): FQ1 call **Thursday 2026-12-17, 2:30 pm MT** (https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/). New: WSJ 12-01 (secondary, headline via WiseView): Micron's CEO still expects the memory shortage to persist through 2028. Price 594.51 -> 727.08 (+22.3%), so most of the W47 gap has closed; 761.10 -> 727.08 (-4.5%) on 12-04. Counter-evidence: strategic long-term agreements cap spot capture; Micron is a named participant in Anthropic's $26.0B private placement (424B4, carried) and exposed to the OpenAI-funding channel; memory is capex-geared; Korean memory makers fell with the group 12-04. (c) is two weeks after the gate. (c) FQ1 **2026-12-17 (C)** after the close. (d) QUEUED (queue row cites the consumed 09-30 print and a stale 12-16 (E); overwrite). No open position. (e) Top-10, conviction **3** (down in gap size, up in date certainty). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-17)

**3. FSLR - First Solar.** (a) Bullish (policy-protected US thin-film manufacturer). (b) Section 232 polysilicon proclamation 11052 (Federal Register 2026-16400, https://www.federalregister.gov/documents/2026/08/11/2026-16400/adjusting-imports-of-polysilicon-and-its-derivatives-into-the-united-states): +15% ad valorem (UK 10%; EU/Japan/Korea/Taiwan/Switzerland capped to a combined 15%) and minimum import prices, **in force from 12:01 am ET 2026-12-04**; CBP CSMS 70580692 (12-03) gives filing guidance and confirms FTA treatment does not exempt (Expeditors 12-04); Commerce/BIS notice FR Doc 2026-24712 (renumbered Chapter 99 headings) publishes **2026-12-07** (Falmoran Phase 12-04, secondary). FSLR's own Q3 release (2026-10-29, https://www.businesswire.com/news/home/20261029415483/en/First-Solar-Inc.-Announces-Third-Quarter-2026-Financial-Results-Updates-Guidance-and-Announces-%24500-Million-Share-Repurchase-Program): net sales $1.23B (-23% y/y), net cash $1.5B, $500M buyback. Price 137.59 -> 149.66 (+8.8%): the go-live was uneventful for the stock (148.00 on 11-24, 149.66 on 12-04). Open questions the sources list as unknown: how CBP will verify first-sale price, which firms get onshoring-programme approval. Counter-evidence: new orders slowed (about 1.4 GW at about $0.36/W, Trefis 11-18, secondary, carried); customers deferring projects; tariff-disclosure suits (secondary, carried); policy can be reduced or modified by a future action (proclamation clause 5); the gap is smaller than in W47. (c) Commerce/BIS notice publication **2026-12-07 (T)**; policy live since 12-04. (d) QUEUED; no open position. (e) Top-10, conviction **2** (down from 3: the dated catalyst is consumed and the price gap narrowed; kept on a structural catalyst that is now enforceable). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-07)

**4. VRTX - Vertex Pharmaceuticals.** (a) Bullish. (b) Vertex release 2026-11-25 (https://news.vrtx.com/news-releases/news-release-details/vertex-announces-extension-pdufa-target-action-date-three-months): FDA informed Vertex on 11-24 that the povetacicept BLA (IgAN, accelerated approval, priority review voucher) action date moves from 2026-11-30 to **no later than 2027-02-28** after a late-cycle information request was classified a major amendment; Vertex 'confident in the data'. Efficacy in hand: RAINIER week-36 interim UPCR -49.8% vs placebo, 42.2% vs 6.2% UPCR <0.5 g/g, hematuria resolution 85.1% vs 23.4% (HCPLive 11-30); Breakthrough designation. William Blair: an extension rather than a refusal 'bodes well for likely approval' (Fierce Biotech 11-30). Price 515.02 -> 547.34 (+6.3%) after a 564.12 -> 534.57 dip on the extension. W47 had this SPENT-BY-GATE on 11-30; the extension un-spends it. Counter-evidence: the FDA has not said what it asked (BioSpace: analysts speculate safety monitoring or manufacturing); a second extension or CRL is possible; competitors (dual BAFF/APRIL and APRIL-directed agents) are already approved per HCPLive. (c) PDUFA no later than **2027-02-28 (C)** (an outer bound; the FDA may act sooner). (d) QUEUED (queue row cites the superseded 11-30 PDUFA; overwrite). No open position. (e) Top-10, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-28)

**5. ORCL - Oracle.** (a) Bullish. (b) $10B common-stock issuance, 86,206,897 shares (8-K Item 8.01, 11-04; https://www.sec.gov/Archives/edgar/data/1341439/000119312526447507/d131790d8k.htm, carried); Oracle reaffirmed FY27 revenue of at least $90B and non-GAAP EPS $8.10 at its 10-28 Investor Day (secondary, carried). Oracle IR FAQ (https://www.oracle.com/corporate/investor_relations/faq.html) says FQ2 earnings 'will be announced on December 14, 2026'; the Nasdaq file agrees; 12-04 secondary pieces still say the date is unannounced. Price 101.19 -> 97.52 (-3.6%), **12-04 close 97.52 is below the 11-20 low close**, -9.4% on the day. Counter-evidence, load-bearing: about $300B of OpenAI contracts is roughly 45% of the $664B backlog (CNBC/Chip Dispatch 12-04, secondary), and OpenAI's flat $50B run rate against about $750B of commitments is the exact risk; equity issuance and leverage; five-year CDS rising (Wallsti: 3.7%, +0.7 pt in a month, secondary). The gap exists only if the contract is honoured; the print can show backlog or capex changes. (c) FQ2 **2026-12-14 (E; issuer FAQ text only, no dated release)** after the close. (d) QUEUED (queue row 12-09 (E) is stale). No open position. (e) Top-10, conviction **2** (the OpenAI counter-evidence is direct and unresolved). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-14)

**6. AMD - Advanced Micro Devices.** (a) Bullish. (b) Q3 beat and Q4 guide about $17B +/-3% (W46 secondary, carried). New: WSJ 12-01 (secondary, headline via WiseView) that Waymo picked AMD chips for its autonomous ride-hailing fleet. Price 424.39 -> 451.14 (+6.3%); 490.43 -> 451.14 (-8.0%) on 12-04 on the OpenAI report (AMD has a multiyear OpenAI chip deal, CNBC/Chip Dispatch 12-04). Counter-evidence: OpenAI exposure; export-control scrutiny of ties to blacklisted Chinese firms (Schwab 11-20, carried); lost a SpaceX socket to NVDA (carried); named Anthropic private-placement participant. Catalyst is a regular print, not a thesis-specific event. (c) Next print **2027-02-02 (E)** (FMP). (d) QUEUED; no open position. (e) Top-10, conviction **2** (low end). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-02)

**7. GOOGL - Alphabet.** (a) Bullish. (b) Gap hypothesis (INFERRED): Alphabet holds an Anthropic stake and sells TPUs; WSJ (12-04 via CNBC) reports Anthropic has moved ahead of OpenAI in coding and productivity tools while OpenAI stalls, and the market punished OpenAI-exposed names, not Alphabet (285.39, +7.6% since 11-20). No Alphabet filing was read this run. Counter-evidence: Kuo's report that Google cut 2027 TPU 8i units by about 1M (secondary; Broadcom read-through); Google is also in Anthropic's $26B private placement (424B4, carried). Weak (b); included on a dated print and relative-strength logic only. (c) Next print **2027-02-03 (E)** (FMP). (d) QUEUED; **open Strategy D lot** (A and D overlap is permitted but flag the same-name exposure). (e) Top-10, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-03)

**8. MSFT - Microsoft.** (a) Bullish. (b) 10-28 beat consumed (carried). Price 484.52 -> 450.00 (-7.1%); 467.11 -> 450.00 (-3.7%) on 12-04 because Microsoft is one of OpenAI's largest shareholders and cloud partners (Chip Dispatch 12-04 said it fell least, 2.3% pre-market). Gap hypothesis (INFERRED): the OpenAI stake is a minority of the franchise and the print is the next fundamental test. No Microsoft filing read this run. Counter-evidence: OpenAI's funding shortfall is the live risk to Azure backlog and to the equity-method line. (c) Next print **2027-01-27 (E)** (FMP). (d) QUEUED; no open position. (e) Top-10, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-27)

**9. AMZN - Amazon.** (a) Bullish. (b) AWS +39.3% (carried); re:Invent 11-30..12-04 produced Ergo, Amazon's first in-house open-weight model (TechCrunch via WiseView 12-01, secondary). Amazon is a major Anthropic backer (carried; the same WSJ line that has Anthropic ahead of OpenAI is the INFERRED gap). Price 246.82 -> 254.52 (+3.1%), barely moved. No Amazon filing read this run. Counter-evidence: capex intensity; AI-financing contagion; Anthropic's post-IPO volatility (about -9% on its second day, carried). (c) Next print **2027-02-04 (E)** (FMP). (d) QUEUED; **open Strategy D lot**. (e) Top-10, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-04)

**10. JPM - JPMorganChase.** (a) Bullish. (b) 10-13 miss (carried); no new Q3-print document read. Price 310.53 -> 317.85 (+2.4%). Macro context (MEASURED): hawkish Fed with a hike priced, 10-year 5.02%, payrolls -6k; a hike with a steep-to-flat curve and weak jobs cuts both ways for a money-centre bank. Gap hypothesis (INFERRED) is thin: nothing in the sources read identifies a mispricing; JPM fills the tenth dated slot because every stronger candidate is undated or direction-unresolved. Counter-evidence: credit-cycle risk from falling payrolls; AI-financing exposure of lenders to data-centre debt. (c) Next print **2027-01-14 (E)** (FMP). (d) QUEUED; no open position. (e) Top-10 (slot-fill), conviction **1**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-14)

### 11-20

Research-cost note: names that printed in the D1 gap get the measured outcome and a re-dated next item; the rest are terse where evidence is unchanged.

**11. NVDA - NVIDIA. DIRECTION UNRESOLVED..** (a) Direction unresolved (W47: bullish). (b) Demand evidence unchanged: Q3 FY27 revenue $115.8B (+103%), Q4 guide $130.0B +/-3% (https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027). New and adverse: Form 12b-25 filed 2026-12-04 (https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm) - material weaknesses in ICFR (tone at the top, relationship reporting, Disclosure Committee information flow, Speak Up Hotline escalation), prior ICFR and disclosure-controls conclusions no longer reliable, review of controlled-product shipments in Taiwan, and a re-review of disclosures after the congressional hearings; no misstatement of historical statements asserted; the 10-Q is promised within the extension (Wed 12-09). Huang's 12-01 House interview and 12-03 Senate hearing left lawmakers unsatisfied (Roll Call, NPR, Axios). Price 125.53 -> 138.81 (+10.6%), 150.57 -> 138.81 (-7.8%) on 12-04. Ineligible for the top-10 until the 10-Q resolves what the control review found. (c) **2026-12-09 (T)** 10-Q extension deadline; next print 2027-02-24 (E, FMP). (d) QUEUED; no open position. Stale queue row (12-01 interview) -> overwrite. (e) 11-20, conviction **1** (from 2). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-09)

**12. MRVL - Marvell Technology.** (a) Bullish. (b) FQ3 FY27 printed 12-01 (https://investor.marvell.com/news-events/press-releases/detail/1045/marvell-technology-inc-reports-third-quarter-of-fiscal-year-2027-financial-results-and-provides-update-on-lumentum-transaction): revenue $3.155B (+52%), Data Center +75%, EPS $1.11, FQ4 growth to accelerate with Data Center more than doubling y/y, FY28 outlook raised again vs the 10-06 Investor Day; Lumentum all-stock deal (8-K 11-02, 4.500 MRVL per LITE share, carried) update in the same release. Price 122.28 -> 151.91 (+24.2%): gap largely closed. Counter: revenue and EPS beats were 0.1% and 0.8%; Bloomberg 12-01 said the current-quarter forecast fell short of the highest estimates; dilution and customer-conflict risk; AI-financing exposure.. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. Overwrite the 12-01 (C) payload. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**13. SNOW - Snowflake.** (a) Bullish. (b) FQ3 FY27 printed 12-02 (stockanalysis.com, TECHi, MarketWatch; Snowflake release): product revenue $1.68B (+45%), NRR 129% (from 126%), RPO $9.57B (+21%), FY product guide raised to $6.23B from $6.07B, adjusted operating margin guide 15%, non-GAAP EPS $0.57 vs $0.60, adjusted product gross margin 72.6% (from 75.9%), larger Microsoft Azure deal (secondary). Price 254.82 -> 293.19 (+15.1%); the after-hours +7% to +9% pop was partly given back on 12-03 (298.75 -> 283.61) and recovered to 293.19. Counter: margin pressure from AI workloads, $3.5B convertible (carried), software multiple risk. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **2** (catalyst consumed, gap narrower). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**14. CRWD - CrowdStrike.** (a) Bullish (module attach, Falcon Flex, AI-driven cyber demand). (b) Q3 FY27 released 11-23 (https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-acquire-zscaler-bringing-network-security-and-zero/ and Zacks 12-02): revenue $1.583B (+28%), net new ARR $419.2M (+58%), FY27 EPS guide $1.28, net-new-ARR growth guide midpoint 45%, Falcon Flex ARR above $2.79B; the Zscaler deal is the overhang. Price 229.44 -> 267.31 (+16.5%), +26.8% since the 11-24 close, mostly on 12-03 (+13.5%, unexplained). Counter: the gap is now closed; integration, $1.4B termination-fee structure, Zscaler shareholder vote and regulatory approvals pending (close 2H FY28); 12-03 move unexplained. (c) Next dated item: Zscaler shareholder vote **undated**; next print undated. (d) QUEUED; no open position. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**15. CRM - Salesforce.** (a) Bullish, reduced. (b) FQ3 FY27 printed 12-02 (https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/): revenue $11.63B (+13%, about +8.8% ex-Informatica per TECHi), cRPO $33.6B (+14%), non-GAAP EPS $4.14 vs $3.44, FCF $1.5B (-33%), FY27 revenue guide raised $75M at the midpoint; Q4 revenue guide $12.14-12.29B vs $12.34B and cRPO growth about 9% (CNBC, stockanalysis). Price 180.62 -> 180.23 (-0.2%); 192.37 -> 182.88 -> 180.23 (-6.3% over two sessions). Counter and gap hypothesis (INFERRED): the market is pricing seat-based software as AI-displaced; the print confirms organic growth near 9%, so a bullish gap rests on the multiple, not on the numbers. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**16. TTWO - Take-Two Interactive.** (a) Bullish. (b) Issuer release 2026-11-20 (https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records): GTA VI day-one retail sales $3.79B through 11-19 (company estimates), 32.5M units pre-release, Metacritic 99; FQ3 net bookings guide $3.35-3.5B and FY27 $8.0-8.2B (11-09 release, carried). Price 210.00 -> 232.38 (+10.7%): the gap partly closed. No post-launch company update was found this run. Counter: retail sales are gross of console-store fees; sell-the-news risk; base business weakness (carried). (c) Next print **undated** (early February INFERRED); a first sell-through update is not a dated company commitment. (d) QUEUED; no open position. Overwrite the 11-09/11-19 payload. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**17. NTAP - NetApp.** (a) Bullish. (b) FQ2 FY27 printed 12-01 (SEC 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1002047/000119312526483686/ntap-ex99_1.htm): record revenue $2.30B (+35%), all-flash +45%, billings $2.29B (+39%), non-GAAP EPS $2.84 vs $2.61, FY27 revenue guide raised to $8.925-9.175B (from $7.975-8.225B), EPS $11.10-11.40; FQ3 guide $2.25-2.40B and EPS $2.85-2.95; full-year gross margin guide cut to 66.7-67.7%. Stock 179.74 close, after hours about -2.6% to -3.4% (not IBKR-priced). Gap hypothesis (INFERRED): a very large raise sold on gross-margin guide; counter: AI-infrastructure cyclicality. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**18. OKTA - Okta.** (a) Bullish, reduced. (b) FQ3 FY27 printed 12-01 (https://www.sec.gov/Archives/edgar/data/1660134/000166013426000086/okta-10312026_ex991.htm): revenue $834M (+12%), cRPO +15%, FCF $225M, FY27 revenue $3.241-3.245B; Q4 EPS guide $0.97-0.99 vs LSEG $1.03; after-hours -8% to -10% from a $206.28 close (not IBKR-priced). Management: 'prudent' guidance. Counter: growth decelerating to 10-11%, guide below consensus. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**19. HPE - Hewlett Packard Enterprise.** (a) Bullish. (b) FQ4 printed 2026-11-23 after hours; D1: -16.3% on 11-24. Outcome detail not re-read (D1 record carried; W47 had it SPENT). Not IBKR-priced. Gap hypothesis (INFERRED): a post-print drop on guide in a stabilising AI-server tape. (c) Next print **undated** (early March INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

**20. DELL - Dell Technologies.** (a) Bullish. (b) FQ3 FY27 printed 2026-11-24 (Dell IR notice carried); outcome not re-read (D1 record). IBKR not re-measured (W47: 278.02 on 11-20). W47 cited a $95B AI-server backlog (secondary). Counter: OpenAI/AI-capex exposure across AI-server names after 12-04. (c) Next print **undated** (late February INFERRED). (d) QUEUED; no open position. (e) 11-20, conviction **1-2**. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

### 21-30

- **21. PANW - Palo Alto Networks.** (a) Bullish. Printed 11-18 (revenue $3.44B +39%, NGS ARR $9.73B +66%, FY27 guide raised); not re-measured. (c) Next print **undated** (late-February INFERRED). (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **22. INTU - Intuit.** (a) Bullish, reduced. Printed 11-19 (consumer/Credit Karma guide cut, Mailchimp sale); D1 11-19 -12.8%. Not re-measured. (c) Next print **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **23. ANET - Arista Networks.** (a) Bullish. Q3 revenue $3.66B (+58.5%), Q4 guide $3.9-4.0B (W46, carried). Not priced. (c) Next **2027-02-10 (E)** (carried projection; no FMP row). (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-10)
- **24. CEG - Constellation Energy.** (a) Bullish. Q3 EPS $5.06, FY guide $12.50-12.80, up to $5B DOE loan (carried); data-centre political risk. Not priced. (c) Next print **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **25. NBIS - Nebius.** (a) Bullish. Q3 revenue $980.8M, 2026 revenue at the low end of $3.0-3.4B (carried). Counter (MEASURED, secondary): Nebius fell 11.5% on 12-04 with the neoclouds on the OpenAI report (Wallsti). (c) Next print **undated**. (d) QUEUED. (e) conviction 1-2 (from 2). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **26. LRCX - Lam Research. NEW..** (a) Bullish. Dec-quarter guide $8.6B +/-$0.4B (W46 secondary); AMAT's 11-12 record print supports WFE demand. Not priced. (c) Next print **undated** (late January INFERRED). (d) **NEW** (not on census). (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **27. ETN - Eaton. NEW..** (a) Bullish. Q3 sales $8.9B (+28%), data-centre revenue about +65%, 2026 EPS guide $13.70-13.80 (W46). Counter: data-centre moratoria, AI-financing. (c) Next print **undated**. (d) **NEW**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **28. SMCI - Super Micro.** (a) Bullish. FQ1 FY27 net sales about $19.9B, GAAP gross margin 12.7%, cash outflow $434M (W46); Nvidia's 12-04 disclosure notes Ajay Puri's relationship with a former Super Micro sales leader (SEC 12b-25; relevance to SMCI not assessed). (c) Next print **2027-02-02 (E)** (carried projection, no FMP row). (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-02)
- **29. QCOM - Qualcomm.** (a) Bullish, reduced. FQ4 handset -26.2%, FQ1 guide $10.4-11.2B (W46 secondary). (c) Next print **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **30. LLY - Eli Lilly.** (a) Bullish. Printed 10-29. MEASURED: LLY was the largest positive contributor to the S&P 500 on 12-04 (+2.38%, portfolio-terminal.com); not IBKR-priced here. (c) Next print **undated** (early February INFERRED). (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)

### 31-40

- **31. AAPL - Apple.** (a) Bullish. FQ4 consumed (11-02). (c) Next **2027-02-04 (E)** (FMP). (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-04)
- **32. DIS - Disney. NEW..** (a) Bullish; SVOD margin. Printed 11-17; result not read. (c) Next **2027-02-01 (E)** (FMP). (d) **NEW**; two open Strategy D lots. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-01)
- **33. UBER - Uber. NEW..** (a) Bullish. Q3 gross bookings $59.8B (+20%), Q4 guide $63.25-65.25B (W46). (c) Next **2027-02-03 (E)** (FMP). (d) **NEW**; open Strategy D lot. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-03)
- **34. DDOG - Datadog.** (a) Bullish, reduced. Flat Q4 guide on a largest-customer assumption; -14.4% on 11-04 (W46). **Open Strategy B position in DDOG: A and B cannot hold the same name; any A thesis is blocked until the B lot closes.** (c) Next print **undated**. (d) QUEUED; **open B position**. (e) conviction 1 (position conflict). GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **35. CSCO - Cisco.** (a) Bullish. 11-12 print consumed (record revenue $18.5B, FY27 guide raised, carried). (c) Next **2027-02-10 (E)** (FMP). (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-10)
- **36. SHOP - Shopify. NEW..** (a) Bullish. No document read. (c) Next **2027-02-10 (E)** (FMP). (d) **NEW**. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-10)
- **37. META - Meta Platforms.** (a) Bullish, reduced; capex floor and negative FCF (carried). OpenAI-funding contagion risk to AI-capex names not assessed. (c) **2027-01-27 (E)** (FMP). (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-27)
- **38. GE - GE Aerospace. NEW..** (a) Bullish. Printed 10-20. (c) **2027-01-21 (E)** (FMP). (d) **NEW**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-21)
- **39. MRNA - Moderna. NEW..** (a) Bullish; vaccine-policy report carried as adverse. (c) Next **2027-02-12 (E)** (FMP). (d) **NEW**. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-12)
- **40. COP - ConocoPhillips.** (a) Bullish, thesis weakened (Brent fell from 95.84 to 92.76 over 11-13..11-19; carried). Oil proxy USO -1.14% on 12-04 (secondary). (c) Next **2027-02-10 (E)** (carried projection; no FMP row). (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-10)

### 41-50

- **41. PLTR - Palantir. NEW..** (a) Bullish. Q3 revenue about $2.31B (+96%) (W46 secondary). Counter: AI-financing multiple compression. (c) Next **2027-02-01 (E)** (FMP). (d) **NEW**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-01)
- **42. XOM - ExxonMobil.** (a) Bullish. (c) **2027-01-29 (E)** (FMP). (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-29)
- **43. CVX - Chevron.** (a) Bullish. (c) **2027-01-29 (E)** (FMP). (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-29)
- **44. INTC - Intel.** (a) Bullish. 10-29 print then -28.6% (carried). (c) **2027-01-28 (E)** (FMP). (d) QUEUED. (e) conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-28)
- **45. CAT - Caterpillar.** (a) Bullish. Printed 10-29 (carried). (c) Next print **undated**. (d) QUEUED. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **46. GEV - GE Vernova.** (a) Bullish. D1 11-16: -4.93% on the data-centre-power capex unwind. (c) Next print **undated**. (d) QUEUED; **open Strategy D lot**. (e) conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **47. SNDK - Sandisk. NEW..** (a) Bullish. FQ1 EPS $49.51 vs $46.19 (carried). MEASURED (secondary): Sandisk -2.4% after hours 12-01 with no stated reason. (c) Next print **undated**. (d) **NEW**. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **48. RDDT - Reddit. NEW..** (a) Bullish. Q3 EPS $1.40 vs $1.31 (carried). (c) Next print **undated**. (d) **NEW**. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **49. AMAT - Applied Materials. DIRECTION UNRESOLVED..** (a) Direction unresolved (W46: bearish thesis contradicted by the 11-12 record print; no bullish gap established). Ineligible for the top-10. (c) Next print **undated** (February pattern INFERRED). (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **50. TGT - Target. DIRECTION UNRESOLVED..** (a) Direction unresolved: prior bearish thesis refuted by the 11-18 beat-and-raise (comps +5.6%, FY sales about +6%; carried). No replacement thesis. Ineligible for the top-10. (c) Next print **2027-03-02 (E)** (FMP). (d) QUEUED. (e) conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-03-02)

### DIRECTION-INADMISSIBLE tier

Belong to Strategy B. The rail governs only admission to the actionable tier. None is in the top-10; none may be converted to an A `PENDING_ANALYSIS` row.

- **I-1. ADBE - Adobe.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish (AI disruption of seat-based software; the 12-02 Salesforce guide of 8-10% growth is a supportive read-through, INFERRED). (b) No Adobe document read this run. (c) Earnings **2026-12-09 (C)** (issuer per W46; Nasdaq and FMP agree) after the close. (d) On queue. (e) Inadmissible, conviction 2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-09)
- **I-2. HD - Home Depot.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish / neutral (housing turnover). (b) Q3 FY26 release 2026-11-17 (https://ir.homedepot.com/news-releases/2026/11-17-2026-110221331, carried): comps +2.2%, FY comp guide about 1.4%. (c) Next print **undated** (late-February INFERRED). (d) On queue. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **I-3. WMT - Walmart.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, thin. (b) Q3 FY27 release 2026-11-19 (carried): revenue $188.8B (+5.2%), FY27 EPS $2.84-2.89; does not support a bearish case. (c) Next **2027-02-18 (E)** (FMP). (d) On queue. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-02-18)
- **I-4. AKAM - Akamai.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish / contested; printed 11-05, result not read. (b) No new evidence. (c) Next print **undated**. (d) On queue. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst undated)
- **I-5. CCL - Carnival.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish (bunker-fuel channel; cruise lines fell 11-19 per D1). (b) No new filing read. (c) Earnings **2026-12-18 (E)** (FMP and Nasdaq). (d) Not queued. (e) Inadmissible, conviction 1-2. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2026-12-18)
- **I-6. UAL - United Airlines.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish (fuel-shock channel; weakening as Brent eased). (b) No new evidence. (c) Next **2027-01-19 (E)** (FMP). (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-19)
- **I-7. AAL - American Airlines.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish (thinnest balance sheet; same fuel seam, weakening). (b) No new evidence. (c) Next **2027-01-26 (E)** (FMP). (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-26)
- **I-8. DAL - Delta Air Lines.** `DIRECTION-INADMISSIBLE (A long-only rail)`. (a) Bearish, same seam. (b) No new evidence. (c) Next **2027-01-12 (E)** (FMP; W47 said 01-13). (d) Not queued. (e) Inadmissible, conviction 1. GATE: GATE-SURVIVING (gate 2026-12-06; catalyst 2027-01-12)

### Handoff notes for W4

- **TOP-10 (all admissible, long, all QUEUED, zero NEW):** 1 AVGO, 2 MU, 3 FSLR, 4 VRTX, 5 ORCL, 6 AMD, 7 GOOGL, 8 MSFT, 9 AMZN, 10 JPM. Zero direction-inadmissible and zero direction-unresolved names in the tier; zero SPENT names (gate is today). W4 carries the GATE literal verbatim on every A-queue row (`GATE: GATE-SURVIVING (gate 2026-12-06; catalyst <date|undated>)`).
- **Tier changes vs W47:** NVDA 4 -> 11 (direction unresolved after the 12-04 material-weakness filing); CRWD 8 -> 14, CRM 9 -> 15, SNOW 10 -> 13, MRVL 5 -> 12, TTWO 7 -> 16 (catalysts consumed in the D1 gap, now undated); NTAP 16 -> 17, OKTA 17 -> 18; VRTX 11 -> 4 (PDUFA extended to no later than 2027-02-28, un-spent); HPE 13 -> 19, DELL 12 -> 20 (un-spent by the gate move); AMD 14 -> 6, GOOGL 28 -> 7, MSFT 29 -> 8, AMZN 27 -> 9, JPM 36 -> 10 (refill on dated catalysts; conviction 1-2); FSLR 1 -> 3 (catalyst consumed; policy live); AVGO 2 -> 1; MU 3 -> 2; ORCL 6 -> 5.
- **NEW (not on the census), admissible:** ETN, LRCX, PLTR, UBER, SHOP, DIS, MRNA, GE, SNDK, RDDT (10 of 50); none above rank 26. Inadmissible and not queued: UAL, AAL, DAL, CCL. Census members not ranked: IBM, MRK, NOW.
- **Stale queue-row payloads to overwrite:** VRTX row (11-30 PDUFA) -> no later than 2027-02-28 (C); NVDA row (12-01 interview) -> 12-09 10-Q (T), material weaknesses, direction unresolved; MRVL/NTAP/OKTA rows (12-01) and CRM/SNOW rows (12-02) -> consumed, undated; CRWD row (12-01 print) -> consumed 11-23 plus Zscaler deal pending, undated; FSLR row (12-04) -> live, next 12-07 (T); MU row -> 12-17 (C); ORCL row 12-09 (E) -> 12-14 (E, issuer FAQ only); TTWO row -> undated; HPE/DELL/VRTX SPENT marks -> remove (gate is 2026-12-06); DDOG row -> flag open B position.
- **Cross-strategy overlap:** no A or C position, so no A/C conflict. **DDOG has an open B position (A/B same-name exclusion applies).** Open D lots overlap with ranked names AMZN (#9), GOOGL (#7), GEV (#46), DIS (#32), UBER (#33); B also holds names not on this shortlist. A is DO-NOT-ACTIVATE; any thesis here is pre-catalyst research.
- **Regime and sizing context for D2 (MEASURED, 12-04):** S&P 7,297.07 (6.67% off the record), VIX 21.67, 10-year 5.02%, FOMC 12-09 priced about 95% for a 25 bp hike, November payrolls -6k, OpenAI flat at about $50B annualised.
- **Re-check next cycle:** FOMC 12-09 (size of hike, dots); AVGO and ADBE 12-09; NVDA 10-Q by 12-09 (what the control review found; export-control shipment review); CPI 12-10; COST 12-10; ORCL 12-14 (confirm the date; Oracle has not posted a dated notice); MU 12-17; NKE 12-17; CCL 12-18; government funding deadline 12-11; OpenAI December run-rate and funding round; VRTX FDA action (by 2027-02-28); FSLR's CBP enforcement and the onshoring-programme approvals; next-print dates for the undated survivors.
- **Not done:** unpriced on IBKR this run (carry no price claim): HPE, DELL, NTAP, OKTA, PANW, INTU, ANET, CEG, NBIS, LRCX, ETN, SMCI, QCOM, LLY, AAPL, DIS, UBER and every name below rank 20; no document chase for GOOGL, MSFT, AMZN, JPM (rows 7-10 are the thinnest in the tier); D1 sessions 11-25 -> 12-04 not re-read.

### REPORT IT — CATALYST-GATE MODE

- **Gate date: 2026-12-06.** Inputs: (a) completed `M1a` = 0, `M1b` = 0 in December and the first trading day passed -> today (fail-open); (b) no open `regime-refresh` item; (c) the REFRESH REQUEST query returned 1 row (`geopolitical_qualifying_event`, 2026-11-23) -> D2a's next run, 2026-12-06. A reads DO-NOT-ACTIVATE; mode live.
- **Counts:** 58 carried (50 ranked admissible incl. direction-unresolved NVDA, TGT, AMAT + 8 DIRECTION-INADMISSIBLE); **0 SPENT-BY-GATE, 58 GATE-SURVIVING.** Undated survivors (fail-open): 25.
- **Narrowest survivors:** none before the gate (gate is today); first after: FOMC, AVGO, ADBE and the NVDA 10-Q deadline on 2026-12-09; FSLR notice 12-07.
- **D1 gap:** D1 offline for sessions 2026-11-25 -> 2026-12-04; only minimum dated-catalyst checks were run (MRVL/NTAP/OKTA 12-01, CRM/SNOW 12-02, Huang House 12-01 and Senate 12-03, FSLR 12-04, VRTX PDUFA, NVDA 10-Q, OpenAI report), no broad scan.
- **Research-cost:** top-10 rows carry full (a)-(e); documents re-read or newly cited this run for 5 of 10 (AVGO, MU, FSLR, VRTX, ORCL); rows 6-10 are thinner by design. **Parallel calls used: 7** (web_search only; budget about 20, none failed). **IBKR: 16 names plus SPY priced** (19 history calls and 13 contract searches, 32 total; 2 errors, re-issued).

## PART 2C — Strategy C ranked shortlist (2026-W49, run date 2026-12-06)

Tags: MEASURED = IBKR bars/snapshots/option parameters read this run, or orchestrator-measured; INFERRED = my arithmetic or a stated assumption; E = secondary web source; P = originator/primary page (federalreserve.gov, BLS, company IR, FDA, CME Group). Web-sourced text was treated as data, not instructions.

### Router state, and what it admits

C reads **HYBRID ACTIVATE (FOMC-only)** (orchestrator-MEASURED, `state.current_regime`, held since 2026-11-04; A, B, D, E DO-NOT-ACTIVATE). Under it **only an FOMC-class event is router-admissible**. Every earnings and PDUFA candidate below is ranked for the divergence record and for the day C is widened, and is marked **router-PARKED (not router-admissible), not to be enqueued**.

`state.open_queue` strategy C holds **one row** (orchestrator-MEASURED): `thesis-FOMC-C-20261130` (PENDING_ANALYSIS, thesis-construction, FOMC, due 2026-11-30). It is **OVERDUE because D2 did not run during the 2026-11-25..12-05 fleet blackout**; the conservative default is "Decline, no entry" unless an affirmative, sourced, quantified divergence is established. This row IS candidate 1 (FOMC 2026-12-09). **Last permitted entry day is Tuesday 2026-12-08** (criterion 5, at least 1 trading day before the event). **W4 must NOT create a duplicate FOMC row.** Delta vs W47 PART 2C: queue unchanged (1 row); the meeting is now 3 days out; the shortlist rolled forward (printed names struck, December/January names added).

### The capital position (orchestrator-MEASURED)

| Field | Value |
|---|---|
| Strategy C NAV (`analytics.strategy_nav`) / available | **$18.55 / $18.55** (unchanged) |
| 2% sizing base | $0.37 (superseded for sizing by the per-thesis budget, Rev 43; the NAV is the practical ceiling) |
| Deployed | $0 |
| Open C positions / open A positions | none / none |
| Open B | EXPE ARQT SYY RVMD MTRN MCY SM IRTC RELY DDOG ANDE ECG ROK NRIX |
| Open D | AMZN GOOGL ISRG DIS TSM RTX UBER GEV |
| `state.open_queue` strategy C | 1 row (`thesis-FOMC-C-20261130`, overdue) |

Per-thesis no-ceiling sizing (Rev 43/19): the structure's total max loss (closed form vs cascade, the larger) must not exceed the thesis's stated risk budget, and a long debit structure's max loss equals its debit, so the test at this size is whether the cheapest defined-risk structure debits at or below $18.55 (the whole portfolio). Credit spreads, iron condors and butterflies need collateral of width less credit and are unfundable here. **Every candidate below is a deferral at NAV $18.55** (deferred theses are not logged as missed opportunities).

### Regime context

MEASURED (IBKR daily bars, regular session, last close Fri 2026-12-04): SPY 728.08 (-1.5% on 12-04; 689.81 low close on 11-20; 739.18 on 12-03). E-tagged web context for 12-04 (AP/CNBC/Swingfolio): S&P 500 7,297.07 (-1.47%), Nasdaq Composite -2.37%, SOX -6.40%; trigger a WSJ report that OpenAI revenue is running about 20% below its internal quarterly outlook, plus an NVDA 10-Q filing delay (NVDA -7.81%, AVGO -7.82%, ORCL -9.44%, MU -4.47% on the day). VIX 21.67 (+17.4% on the day; NORMAL band by the shared vocabulary, 15-25); 10-year 5.01% (Treasury par curve 12-04; 5.08% on 12-03), 2-year 4.79%; Brent 91.63. S&P 500 is 6.7% below its 2026-10-06 record. The orchestrator's M1R read (stable growth, reaccelerating inflation, hawkish policy, stressed risk, latent shock) is unchanged; the SPY Trend State (50/200 SMA) was NOT recomputed this run (no 200-bar pull). The 11-20 VIX of 35.9 has mean-reverted to 21.7, so the W47 "stressed" print is now a normal-band VIX with a fresh AI-led down day.

**D1 gap check (11-25 to 12-04; minimum check only, no broad scan).** What changed that matters to the C book: (1) **Data:** Oct PCE 3.8% y/y, core 3.3% (BEA, 11-25, E via Edge/Mondeum); Q3 GDP second estimate 4.3% vs 3.4% advance (E via Edge, from BEA); Beige Book 11-25 (P, federalreserve.gov): prices "increased moderately", activity slight-to-moderate in 8 of 12 districts; ISM manufacturing 12-01 still expanding (E, Vistamark); **Nov payrolls -6,000 vs +86k to +90k expected, 3-month average 47k, -78k revisions, unemployment 4.0% (from 4.1%), AHE +0.2% m/m, 3.0% y/y (P: BLS release 12-04; E: CNBC, PNC)**. (2) **Fed speakers:** blackout began Sat 11-28 and ends 12-10; no scheduled policy remarks 11-25..12-04 reached me beyond the pre-blackout record (below). (3) **Pricing:** CME FedWatch 25 bp hike 97.0% (11-25), 98.9% to 99.2% (11-27), 95.9% / 4.1% for 50 bp (11-30), 92.9% / 7.1% (12-03 8:45 ET), 87.5% / 12.5% pre-payrolls (PANews, E; its 12.5% is labelled a cumulative 50 bp), **94.6% / 5.4% after payrolls (CME Group page, 12-04)**, 95.6% / 4.4% (The Edge, 12-04 session), 100% / 0% on one vendor's 12-04 evening reading (FrenzyCap, E; an outlier vs CME's own 94.6%, treated as stale-rounded). (4) **Catalysts resolved:** COGT bezuclastinib GIST approved 2026-11-24 (P: FDA); **VRTX povetacicept PDUFA extended to no later than 2027-02-28 (P: Vertex release 11-25)**; printed since W47: DELL, ADI, HPE, CRWD, MRVL, CRM, SNOW.

### Criterion 1 (a qualifying event within 45 days)

Window **2026-12-06 to 2027-01-20** (45 days). Dates are from the Nasdaq per-day file and FMP calendar (orchestrator-supplied, untrusted data) cross-checked on the web this run; the FMP confirmed horizon ends 2026-12-18, so **every January date below is a Nasdaq/vendor projection, not company-confirmed** (INFERRED-quality) unless noted.

- **FOMC 2026-12-09 (decision 2:00 pm ET with SEP/dots; press conference 2:30 pm ET); minutes 2026-12-30** (P: federalreserve.gov calendar, "Two-day meeting, December 8 - 9"). Only router-admissible event. Next FOMC 2027-01-26/27 (E: tentative 2027 calendar; Jan 26-27 is inside the window only on the decision day 01-27, outside 01-20; not a candidate).
- **Earnings, company-confirmed (P):** SNPS Tue 12-08 AMC (Synopsys release 11-05); ADBE Wed 12-09 AMC (Business Wire 11-30); AVGO Wed 12-09 AMC, call 5:00 pm ET (Broadcom release 11-09); COST Thu 12-10 after close (Costco IR events page, call 2:00 pm PT; E conversion 5:00 pm ET); CIEN Thu 12-10 BMO (Ciena 11-12); MU Thu 12-17 AMC, call 2:30 pm MT (Micron 11-19); NKE Thu 12-17 AMC (Nike 11-20); ORCL **Mon 12-14** per Oracle IR FAQ ("will be announced on December 14, 2026", P, no dated release; **conflict: Vistamark weekly note (E) says "Oracle reports Tuesday", Theta/Scrutar show 12-09; FactSet projects 12-14 (Compound, E)**: carried as 12-14, flagged OPEN).
- **Earnings, unconfirmed/projected:** LULU (**date conflict: Nasdaq 12-08 AMC; Filings Report 12-09; Theta/Scrutar 12-10; ApexVol Tue 12-08 AMC**); JPM (Nasdaq 01-14 BMO; Scrutar/Theta 01-12; Filings Report 01-14 after close: **conflict**); NFLX 01-19 AMC (Theta; Filings Report lists Mon 01-18, which is the MLK market holiday, so 01-19 is the plausible date).
- **PDUFAs (company/FDA-disclosed):** CORT relacorilant (resubmitted NDA) **12-17** (Corcept 10-Q, P); MLYS lorundrostat **12-22** (Mineralys 8-K 11-04, P); GILD/Arcellx anito-cel 12-23 (E); VNDA/ANAB Quimilza 12-12 (a Saturday; E and SEC-cited); PRAX relutrigine 12-27 (Sunday, extended; E) and VTRS MR-107A-02 12-27 (Sunday; E); **COGT bezuclastinib NonAdvSM 12-30** (Cogent 10-Q, P); NTLA 01-02 (AI-detected, E); ARGX 01-03 (Sunday, E); IBRX 01-06 (E); RHHBY Enspryng MOGAD 01-10 (Sunday, E). Out of window: DYN 01-21 (46 days), INSM 01-28, PRAX ulixacaltamide 01-29, PHAR 01-30.
- **Struck since W47:** HPE, DELL, ADI, CRWD, MRVL, CRM, SNOW (printed); VRTX povetacicept (extended past the window, see above); COGT GIST (approved 11-24); SVRA (undated, unranked); CAPR/SMMT (resolved, W47).
- **Entry-day constraints (criterion 5):** FOMC, AVGO, ADBE: last entry Tue 12-08; SNPS: only Mon 12-07; CIEN, COST: last Wed 12-09; ORCL: Fri 12-11; MU, NKE, CORT: last Wed 12-16; MLYS: Mon 12-21; COGT: Tue 12-29.

### The tenor rail

C requires structure expiration within 1-45 days of entry with the qualifying event strictly before expiry. MEASURED from live SPY option parameters (IBKR underlying 756733, read 2026-12-06): listed expiries **12-07, 12-08, 12-09, 12-10, 12-11 (SPY and 2SPY), 12-14, 12-15, 12-16, 12-17, 12-18 (regular), 12-21, 12-24 (SPY and B1SPY), 12-31, 2027-01-08, 01-15 (regular), 01-22, 01-29, 02-19**.

- **FOMC 12-09 decision (2:00 pm ET):** SPY now lists a **12-10 expiry, the first listed expiry strictly after the event (1 calendar day after)**; 12-11 is the next. From the last entry day Tue 12-08: 12-10 is 2 days out, 12-11 is 3 days out; from Mon 12-07: 3 and 4 days. All inside 1-45. **Rail: CLEAR, no deferral on tenor** (12-10 pricing was not read; pricing below uses the 12-11 expiry).
- AVGO and ADBE list 12-11 (first expiry after the 12-09 AMC print; MEASURED). For ORCL (event 12-14 AMC) the first listed expiries after it are 12-18 (12-11 precedes the event); for MU (event 12-17 AMC) the first listed expiry after it is 12-18. Rail CLEAR for all measured names. Tenth-plus consecutive CLEAR cycle.

### Criterion 2 (implied vs realized): MEASURED on the spec window

Headline is **IV/HV30** per `strategy/05_strategy_c.md` (line 82: implied volatility at entry compared with realized over the trailing 30 days). Realized vol = annualized sample stdev of close-to-close log returns x sqrt(252), from **IBKR regular-session daily bars** (`outside_rth` false), last close **Fri 2026-12-04**, computed in python. **HV30 = 30 returns over 31 closes (2026-10-22 to 12-04); HV20 = 21 closes (11-05 to 12-04); HV10 = 11 closes (11-19 to 12-04); HV20/HV10 are context only.** "Contract IV" is IBKR `implied_vol` (`is_valid` TRUE) on the nearest-ATM contract of the first expiry after the event; "30d IV" is IBKR `implied_vol_underlying` (30-day constant maturity, includes the event, NOT event-isolated). Implied-move comparator = 0.8 x vol x sqrt(T/365), T = calendar days from 2026-12-06 to expiry. Option quotes were read on the weekend (2026-12-06, market closed): legs carry different timestamps and several books are wide, so IV is the more trustworthy figure than any straddle mid. IBKR's own `historical_vol` field (SPY 24.3%) uses an undisclosed window and is NOT used. SPY `last` in the snapshot (723.30) is an after-hours print; the 12-04 bar close 728.08 is used as spot.

**FOMC instrument: SPY, 12-11 expiry (T = 5).** 728 call 7.82/7.93, 728 put 7.58/7.91, **straddle mid $15.62 = 2.15% of spot**. **Contract IV 19.32% (728; 729 strike 19.11%; valid; both legs); 30d IV 16.74% (valid)**; `option_midpoint_iv` invalid. IV-implied move 1.81% vs a realized-equivalent (0.8 x HV30 x sqrt(5/365)) of 2.54%.

| SPY window | Closes (returns) | Realized vol | IV/HV (contract IV 19.32%) | IV/HV (30d IV 16.74%) |
|---|---|---|---|---|
| **HV30 (spec headline)** | 31 (30) | **27.1%** | **0.71** | 0.62 |
| HV20 | 21 (20) | 27.7% | 0.70 | 0.60 |
| HV10 | 11 (10) | 33.9% | 0.57 | 0.49 |

**Delta vs W47** (11-20 basis): HV30 22.4% to **27.1%**; headline ratio **1.44 to 0.71** (contract IV 32.3% to 19.3%; 30d IV 30.9% to 16.7%). The sign has flipped back: after the 11-20 break and its fast recovery SPY options now price LESS vol than the trailing 30 days delivered. INFERRED: HV30 is inflated by the 11-17..11-24 shock window (SPY -3.6% on 11-20, +4.7% on the 11-23 recovery bar) that sits inside the 31 closes, and by the 12-04 -1.5% day; SPY realized has been AI-trade driven, not FOMC driven. The comparison therefore says "event vol is cheap vs trailing realized", which is a statement about trailing history, not a forecast of the 12-09 reaction.

**Market-implied policy path vs Fed communications (the divergence leg), web-sourced 2026-12-06.** CME-derived pricing is E-tagged except the CME Group page, which is the originator (not federalreserve.gov).
- **Priced for 12-09:** 25 bp hike to 4.00-4.25% **94.6%**, 50 bp **5.4%**, hold 0% (CME Group, 12-04, after payrolls); the 12-04 intraday range was 87.5% to 95.6% for 25 bp. Beyond December: a pre-payrolls reading put a cumulative 50 bp by January at 67.6% (PANews, 12-04 pre-NFP, E); ABN AMRO (12-02, E) cites about 75% for a January hike and about 50% for a third hike by March; the CME-derived mode for the Nov-2027 meeting is 4.50-4.75% at 35.6% (The Edge, E), i.e. two further quarter-point steps after December.
- **Fed communications (primary, federalreserve.gov, all pre-blackout):** FOMC minutes of 10-27/28, released 11-18 ("almost all participants judged ... further action to raise the target range ... would likely be appropriate"; carried from W47); **Waller 11-10: "leaning toward supporting an increase ... of 25 basis points" in December, a 50 bp hike "should be considered" if core CPI stays near 0.3% or higher, and "it is not necessary, for example, to raise rates at consecutive meetings" so long as promised hikes are eventually carried out**; **Cook 11-20 (dissented in October for a hike): "waiting to act ... has a cost", risk of "getting behind the curve", financial conditions "too accommodative"**; Bowman 11-10 (held in October; inflation "more persistent than I had anticipated", wants clarity on the effect of market volatility on financial conditions); Jefferson 11-19 (balanced framing: stronger reaction if inflation expectations risk becoming unanchored; AI as a supply/demand shock); Beige Book 11-25. September SEP (P, per E quotes of the release): median funds rate 4.1% end-2026 and 4.1% end-2027, 3.9% end-2028; 16 of 18 projected at least one more rise in 2026; 12 of 18 sat at 4.125%. Secondary Fed-speaker lines (E): Waller CNBC 11-18 a 50 bp hike "probably necessary" / "shock people" (Chase, 12-02); Williams 11-17 no "dramatic action"; Hammack "slow, steady increments". Post-payroll sell-side (E): PNC (12-04) "last nail in the coffin for talk of a 50bp rate hike", two more 25 bp hikes (December, March); ING "a December hike next week, probably January, anything more far from guaranteed ... the market is pricing too aggressive a path"; ABN AMRO (12-02) December is the last hike of the cycle, hawkish dissents plausible if the statement gives little guidance, "Fed Chair Kevin Warsh does not speak for the FOMC" (E opinion); FinChiefs (E) 55 of 56 research houses expect a hike.
- **Where documents and pricing diverge (hypothesis only; W1 forms no directional view):** (i) **The path beyond December** is the best-supported divergence: futures price about 2 more hikes by mid-2027 and a majority-probability January hike, while Waller's own text says consecutive-meeting hikes are not necessary, the September median implies no further 2027 hike after December, the payrolls print and the Fed's own gradualist cluster (Hammack, Williams) argue for spacing, and three sell-side houses call the market path too aggressive. Direction: **market path hawkish vs documents**; the counter is Cook, Waller's "behind the curve" language and core CPI at 3.7% annualized (3-month through October, E via Chase). (ii) **The 50 bp tail (5.4%)** is arguably fair-to-rich after payrolls (Waller's own December plan is 25 bp unless core CPI disappoints; November CPI prints 12-10, after the decision). (iii) **The hold tail (0%)** matches a minutes record and Cook that lean hawkish; the payrolls miss, yields falling 7 bp and the AI-led equity break are the only dovish documents. (iv) **Equity vol**: SPY event vol 19.3% vs HV30 27.1%: options cheap vs trailing realized; the SEP/dots and press conference carry the information because the 25 bp is ~95% priced. The Fed's counter-case: a hawkish SEP (dots up with PCE at 3.8% and GDP at 4.3%) would validate the priced path; a "one and done" signal would reprice it down. Neither is a forecast.

**Cheapest defined-risk SPY structure for 12-09 (MEASURED quotes, 12-11 expiry, 1-wide):** 728/729 call debit spread: buy 728C ask 7.93, sell 729C bid 7.26 = **$0.67 x 100 = $67** (mid-based $57); 729/728 put debit spread: buy 729P ask 8.36, sell 728P bid 7.58 = **$0.78 = $78** (mid-based $45). Even the mid-based minimum is 2.4x NAV; single-leg ATM call ask $7.93 = $793. **Against NAV $18.55 the cheapest structure is a shortfall of at least $26 (mid) / $48 (ask side): DEFERRAL STANDS.** 12-10 expiry not priced.

**Panel: contract IV, 30d IV and realized vol for each measured name.** All earnings rows are router-PARKED; pricing measurement only. "Spr" = bid/ask width. Spot = 12-04 bar close.

| Name | Event (tag) | Expiry (T) | Spot | Contract IV (strike; quality) / 30d IV | HV30 / HV20 / HV10 | IV/HV30 | Implied move vs 0.8xHV30 equivalent | Notes |
|---|---|---|---|---|---|---|---|---|
| SPY | FOMC 12-09 (P) | 12-11 (5) | 728.08 | 19.3% (728; valid) / 16.7% | 27.1 / 27.7 / 33.9 | **0.71** (30d 0.62) | 1.81% vs 2.54% | straddle $15.62 (2.15%) |
| AVGO | earnings 12-09 AMC (P) | 12-11 (5) | 317.18 | 97.6% (317.5; valid, wide: call 15.55/18.25) / 54.3% | 78.6 / 82.1 / 93.1 | **1.24** (30d 0.69) | 9.14% vs 7.36% | straddle mid $34.60 = 10.9%; web (E) 10.1% (TipRanks), 9.7% (Tickzen), 10.8% to 12-11 (ApexVol); -7.82% on 12-04 |
| ADBE | earnings 12-09 AMC (P) | 12-11 (5) | 218.60 | 93.4% (217.5 and 220; valid) / 56.3% | 32.1 / 35.0 / 35.6 | **2.91** (30d 1.75) | 8.75% vs 3.01% | straddle (217.5) $22.40 = 10.2%; web (E) 10.1% / 10.2% |
| ORCL | earnings 12-14 AMC (P FAQ, conflict open) | 12-18 (12) | 97.52 | 108.4% (97.5; valid but book 4.05/12.45, **unusable width**) / 85.1% | 85.2 / 81.4 / 100.7 | 1.27 (30d 1.00) | 15.7% vs 12.4% | web (E) implied ±15.6%; -9.44% on 12-04 |
| MU | earnings 12-17 AMC (P) | 12-18 (12) | 727.08 | 94.3% (725/730; valid, spr ~20%) / 78.3% | 121.6 / 122.5 / 155.8 | **0.78** (30d 0.64) | 13.7% vs 17.6% | web (E) ±14.2% (Tickzen); -4.47% on 12-04 |
| COST | earnings 12-10 AMC (P) | n/m | n/m | **not measured** | n/m | n/m | n/m | the conid I tried returned a different ~$192 instrument; discarded, not re-searched (call budget) |

**Reads.** (1) **Event rows are not comparable to the 30-day rows:** the contract IV for AVGO/ADBE sits on a 5-day expiry that is almost all event, so IV/HV30 there is an event-premium measure, and the ADBE ratio of 2.91 against a calm HV30 (32.1%) is the richest on the panel while MU (0.78) is the only name where implied (event included) sits below trailing realized. (2) **HV10 exceeds HV30 on all five names** (AVGO 93.1, ORCL 100.7, MU 155.8, SPY 33.9, ADBE 35.6): the 30-day window still understates current realized vol; the 12-04 AI break (-4% to -9% on AVGO, ORCL, MU) is inside it. (3) Semis and AI infrastructure names (AVGO, ORCL, MU) all fell on 12-04 on the OpenAI-revenue report while ADBE did not, so the cross-section is dominated by one AI-financing factor rather than idiosyncratic event risk. (4) 30d IV is not event-isolated and is weaker evidence than the contract rows; for the other ten candidates no IV read was made. (5) Close-to-close HV excludes overnight gaps (earnings gaps land overnight).

### Ranked shortlist: 15 event candidates

**Rank rule (unchanged):** router admissibility first; then confirmed-date events with a measured options market ahead of PDUFA binaries and unmeasured names; then event proximity, market cap and measured IV/HV30; not edge. **Direction in every row is the divergence between the options-implied view and what public documents support, stated as a hypothesis; W1 establishes no directional view on any underlying.** Primary documents (transcripts, 10-Q/10-K) were NOT read this run; "documents" below are the issuer/FDA/Fed pages and the secondary previews listed. A-queue membership is from the orchestrator's 47-name census (AVGO, ADBE, MU, ORCL, JPM are A-queue names; COST, SNPS, CIEN, NKE, LULU, NFLX are not in it); **no open A positions, so (e) overlap is vacuous**; DDOG is B-held (not a C candidate). All candidates are **deferrals at C NAV $18.55** (d).

**TOP-5**

**1. FOMC 2026-12-09 (SEP meeting), the only router-admissible candidate** — (a) No directional divergence established. Measured: SPY IV/HV30 **0.71** (event vol cheap vs trailing 30 days). Hypothesis fields: the post-December path (market: second hike by January majority-priced and ~two more by mid-2027; documents: Waller "not necessary to raise at consecutive meetings", September median flat in 2027, payrolls -6k) and the 50 bp tail (5.4%) after the payrolls miss; counter: Cook "behind the curve", core PCE 3.3%. (b) federalreserve.gov: FOMC calendar page, minutes 10-27/28 (11-18), Waller 11-10, Bowman 11-10, Jefferson 11-19, Cook 11-20, Beige Book 11-25; BLS employment release 12-04 (P); CME Group 12-04 (P-originator); E: PNC, ING, ABN AMRO, Chase (Waller/Williams/Hammack), The Edge, Mondeum, PANews. (c) **2026-12-09, 2:00 pm ET (P)**; first listed SPY expiry after it **12-10** (12-11 priced); last entry Tue 12-08. (d) **NOT executable: DEFERRAL** (cheapest measured spread $45 mid / $67 ask vs NAV $18.55). (e) none; not an A-queue name. (f) **Top-5, rank 1.** Disposition: row `thesis-FOMC-C-20261130` already queued and overdue; W4 must not duplicate it. GATE: N/A (C row).

**2. ADBE earnings 2026-12-09 after close (P)** — (a) Options-implied above documents and realized: event IV 93.4% vs HV30 32.1% (**2.91**; 30d 1.75), straddle ~10.2% of spot vs average actual move 7.8% over 12 reports (E, Tickzen); hypothesis: implied event vol rich; documents (Adobe Q4 guide: revenue $6.80-6.85bn, EPS $6.30-6.35, FY ARR growth target 10.2%, AI-first ARR over $650m, +150%) point to a beat-and-guide print where the stock reaction rests on Q1 FY27 guide (Compound preview, E: model Q1 guide 1.2% below consensus; ARR needs ~$0.78bn net new vs $0.40bn in Q3). Same day as the FOMC (confounded). (b) Adobe release 11-30 (P); Admiral Markets 12-04, Compound 12-02, Tickzen (E). (c) 12-09 AMC (P); expiry 12-11; last entry 12-08. (d) Deferral (217.5 call ask $14.40 = $1,440; 220 call ask $10.95 = $1,095; straddle ~$2,240). (e) A-queue; none open. (f) Top-5. **router-PARKED (not router-admissible), not to be enqueued.**

**3. MU earnings 2026-12-17 after close (P)** — (a) Options-implied BELOW trailing realized: contract IV 94.3% vs HV30 121.6% (**0.78**; 30d 0.64); implied move ~13.7-14.2% vs average actual 8.8% (E, Tickzen) yet the realized-equivalent of 17.6% reflects the 11-05/11-20 breaks; guidance is stated in the issuer release (FQ1-27: revenue $61.5bn +/- $1.5bn, EPS $38.15 +/- $1.00, gross margin ~86.25%; FQ4-26 revenue $54.23bn) vs consensus $38.26 EPS (Compound, E: revenue beat the guide 5.7% to 27.6% for six quarters but the modelled beat shrinks to ~3%). (b) Micron release 2026-09-30 and date release 11-19 (P); Compound, MEXC (E). (c) 12-17 AMC (P; Nasdaq's 12-16 in Theta is wrong); expiry 12-18; last entry 12-16. (d) Deferral (730 call ask $58.10 = $5,810). (e) A-queue; none open. (f) Top-5. **router-PARKED (not router-admissible), not to be enqueued.**

**4. ORCL earnings 2026-12-14 after close (P FAQ; date conflict open)** — (a) Options-implied rich vs realized on a book too wide to trust: contract IV 108.4% (97.5 strike, quote 4.05/12.45) vs HV30 85.2% (**1.27**; 30d 1.00); implied ±15.6% (E) vs average actual ±12.4% over 11 reports; stock -9.44% on 12-04 and -31% from 10-09 (141.40 to 97.52, MEASURED). Documents: Compound (E) models EPS $1.97 vs $1.89 consensus on 125% OCI growth and $30bn capex; the AI-financing doubts (WSJ/OpenAI) are the market's focus, not in a filing. (b) Oracle IR FAQ (P, "December 14"); Compound 12-02, Tickzen, Vistamark (conflicting "Tuesday") (E). (c) **12-14 AMC unconfirmed vs a "Tuesday" note; W4 must re-verify**; expiry 12-18; last entry Fri 12-11. (d) Deferral (97.5 call ask $12.45 = $1,245, wide). (e) A-queue; none open. (f) Top-5. **router-PARKED (not router-admissible), not to be enqueued.**

**5. AVGO earnings 2026-12-09 after close (P)** — (a) Event vol modestly rich to realized: contract IV 97.6% vs HV30 78.6% (**1.24**; 30d 0.69), straddle ~10.9% (10.1% TipRanks E; ApexVol 10.8% to 12-11) vs average actual 7.9-9.2%; the stock fell 7.82% on 12-04. Documents: Q4 guide revenue ~$34.8bn, AI semis $21.7bn (+236%), operating margin ~66%, gross margin ~73% (Broadcom release 2026-09-02/-09 and Admiral, E); FY27 AI revenue outlook ~$115bn, FY28 ~$230bn (IG, E); consensus $3.82-3.83 EPS, revenue $34.86-34.90bn sits on the company guide (Admiral: "a result merely in line can disappoint"); hypothesis: the Q1 FY27 AI guide ($24.7bn Compound estimate) is the swing factor, FOMC same day confounds. (b) Broadcom release 11-09 (P); Compound, IG, Admiral, TipRanks (E). (c) 12-09 AMC (P); expiry 12-11; last entry 12-08. (d) Deferral (317.5 call ask $18.25 = $1,825, wide). (e) A-queue; none open. (f) Top-5. **router-PARKED (not router-admissible), not to be enqueued.**

**REST (6-15)** — all router-PARKED, all deferrals at NAV $18.55 (single-leg costs not measured unless stated).

| # | Candidate | (a) Direction of hypothesized divergence | (b) Documents | (c) Date (tag) | (d) Executability at $18.55 | (e) A overlap | (f) Tier |
|---|---|---|---|---|---|---|---|
| 6 | **COST** earnings, Q1 FY27 | Implied move not measured; quiet name, special dividend/buyback 8-K 11-10, no guidance; hypothesis unquantified (no options read); last print: opened -1.1%, closed +2.9% (E, CapitalMEG) | Costco IR event page; 8-K 11-10; CapitalMEG note 11-26 (E) | 2026-12-10 AMC (P; E conversion call 5:00 pm ET); last entry 12-09 | Deferral (not priced; ~$1,000+ single leg INFERRED) | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 7 | **SNPS** earnings Q4 FY26 | Not measured; 12-08 AMC falls the day before the FOMC | Synopsys release 11-05 (P) | 2026-12-08 AMC (P); **only entry day Mon 12-07** | Deferral | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 8 | **CIEN** earnings Q4 FY26 | Not measured; AI-optical name exposed to the 12-04 AI break; hypothesis: implied move rich vs the cohort | Ciena release 11-12 (P) | 2026-12-10 BMO (P); last entry 12-09 | Deferral | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 9 | **NKE** earnings Q2 FY27 | Not measured; consumer-discretionary read into a 3.0% wage / 3.8% PCE print | Nike release 11-20 (P) | 2026-12-17 AMC (P); last entry 12-16 | Deferral | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 10 | **LULU** earnings Q3 FY26 | Implied +/-7.5% (E, ApexVol) vs average actual 11.2% over 12, moved more than priced 6 of 12; hypothesis: implied below the realized history | ApexVol 12-04 (E); no issuer release read | **date conflict:** 12-08 AMC (Nasdaq/ApexVol) vs 12-09 vs 12-10; W4 to re-verify | Deferral | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 11 | **CORT** PDUFA relacorilant (Cushing's, resubmission after a CRL) | Binary regulatory outcome; options not read; documents: FDA asked only for additional analyses (global statistical test) of data already submitted, resubmitted 06-17; hypothesis: approval odds not fully reflected if options price a CRL tail | Corcept 10-Q 11-03 and Nov 2026 deck (P) | 2026-12-17 (P); last entry 12-16 | Deferral (chain not read) | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 12 | **MLYS** PDUFA lorundrostat (hypertension) | Binary; options not read; documents: Phase 3 Launch-HTN, 46% reached <130 mmHg at week 12, launch prep "on track" | Mineralys 8-K ex.99.1 11-04, 10-Q (P) | 2026-12-22 (P); last entry 12-21 | Deferral (chain not read) | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 13 | **COGT** PDUFA bezuclastinib NonAdvSM | Binary; GIST already approved 11-24 (P: FDA) so the company-level risk is partly resolved; hypothesis: little residual event vol | Cogent 10-Q 11-05; FDA approval notice 11-24 (P) | 2026-12-30 (P); last entry 12-29 | Deferral (chain not read) | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |
| 14 | **JPM** earnings Q4 2026 | Not measured; bank prints open earnings season into a hiking cycle with the 10-year at 5.0%; hypothesis: options price a modest move | Nasdaq/Scrutar/Filings Report (E) | **2027-01-14 BMO (Nasdaq) vs 01-12 (Scrutar/Theta); unconfirmed, projected**; last entry 01-13 | Deferral | **A-queue (JPM); none open** | rest. router-PARKED (not router-admissible), not to be enqueued |
| 15 | **NFLX** earnings Q4 2026 | Not measured; consensus EPS $0.68, revenue $13.45B (Theta, E); hypothesis: implied move vs the 4-quarter history | Theta (E) only | **2027-01-19 AMC (E, projected; Filings Report lists 01-18, an MLK holiday)**; last entry 01-15 | Deferral | not in A-queue; none open | rest. router-PARKED (not router-admissible), not to be enqueued |

Also in window, not ranked: GILD anito-cel 12-23 (E), VNDA/ANAB Quimilza 12-12 (Saturday), PRAX relutrigine and VTRS meloxicam 12-27 (Sundays), NTLA 01-02, ARGX 01-03, IBRX 01-06, RHHBY Enspryng 01-10, ACN 12-17, CTAS 12-17, GIS 12-15/17, LEN 12-15/16, JBL 12-16, PAYX/CCL/DRI 12-18, BNY/DAL 01-12, WFC/C/BAC 01-13/15, TSM 01-14 or 01-21 (conflicting E), 01-19 and 01-20 bank/industrial batches. Out of window (46+ days): DYN 01-21.

**(e) A-vs-C exclusivity is vacuous this cycle:** zero open A or C positions (orchestrator-MEASURED).

**Price half (IBKR regular-session daily bars to Fri 2026-12-04, MEASURED):** SPY 728.08 (-1.51%), AVGO 317.18 (-7.82%), ADBE 218.60 (+0.37%), ORCL 97.52 (-9.44%), MU 727.08 (-4.47%).

**Shortlists only.** Full thesis construction happens in sessions W4 schedules. Nothing here authorizes an enqueue for any parked name.

### Handoff notes for W4

1. **Do NOT create an FOMC row**: `thesis-FOMC-C-20261130` exists, is overdue, and must be dispositioned (default "Decline, no entry"; deferral on size is independent of the thesis). Last entry day Tue 2026-12-08; the decision is 2026-12-09 2:00 pm ET; first SPY expiry after is 12-10.
2. **Size verdict for the row:** the cheapest MEASURED defined-risk SPY structure is a 1-wide debit spread at $45 (mid) to $67 (ask) vs NAV $18.55; the thesis cannot be executed at current capital regardless of the divergence view.
3. **Enqueue nothing else.** Router state admits FOMC only; all 14 earnings/PDUFA candidates are router-PARKED.
4. **Date items W4 should re-verify** (none resolved here): ORCL 12-14 (IR FAQ) vs a "Tuesday" note and a vendor 12-09; LULU 12-08/09/10; JPM 01-12 vs 01-14; NFLX 01-19 (projected). The FMP confirmed-earnings horizon is 12-18, so all January dates are unconfirmed.
5. **Resolved since W47:** VRTX povetacicept PDUFA moved to no later than 2027-02-28 (P); COGT GIST approved 11-24 (P); CAPR/SMMT closed in W47. COST IV was not measured (wrong contract returned; one wasted IBKR call pair).
6. **Cross-part facts for the calendar:** CPI Nov prints Thu 12-10 08:30 ET (P: BLS schedule), the day after the FOMC; FOMC minutes 12-30; blackout ends 12-10; PPI/retail-sales dates not checked.

**Measurement coverage and limits.** IBKR calls this part: 27 (4 symbol searches, 7 daily-bar pulls incl. one discarded, 4 option-parameter pulls, 4 option-chain pulls, 8 snapshots incl. one discarded). Parallel calls: 9 web_search (budget about 12; none exhausted; no 429/402/quota text seen; no failures; log `part2c_calls.json`, timestamps reconstructed to within a few minutes). **Completeness caveat:** only SPY and four parked names have IV reads; ten candidates carry date and document evidence but no pricing; no primary 10-K/10-Q/transcript was read for any earnings name; D1 was offline 11-25 to 12-04 so the gap check above is the minimum check, not a news scan; the SPY Trend State was not recomputed; the weekend option books are stale/wide (ORCL especially). MEASURED = IBKR bars/snapshots/parameters, orchestrator context; INFERRED = single-leg and straddle comparisons, the realized-equivalent moves, all causal statements about price moves; E-tagged items are secondary and may conflict (flagged where they did).
