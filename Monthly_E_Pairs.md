2026-12

# E Pair Divergence Screen — December 2026

SCAN MODE: ROUTER-GATED (E DO-NOT-ACTIVATE — PENDING div-E-202612-1)

**Run 2026-12-06 (M2, deep research), executed inline by OPS2 as a catch-up of the missed 2026-12-01 cycle** (miss_key `M2|2026-12-01`; the 12-01 cron produced no run). Every correlation, beta, volatility and spread below was re-measured this session from IBKR regular-session daily closes. The catch-up evidence window resolved to 35.62 days (`state.routine_catchup_window`, back to M2's own last completed run at 2026-11-01 13:39 UTC): under 1.5× a monthly lookback, single-period, so no missed-period sub-sections and no `CATCHUP` token are owed.

## Activation state — E GATED; PART 1 in full, PART 2 carried forward

- **Read at run start (ROUTER-GATED SCAN RULE):** `state.current_regime` `STRATEGY_ACTIVATION` E = **`DO-NOT-ACTIVATE — PENDING div-E-202612-1`** (D2 2026-12-06 held state on its measured re-risking rail; the review is due 2026-12-07). A held DNA value is GATED.
- **What that changes.** PART 1, its `research-screen` row and the Rev 50 `e_corr_*` fields run in full. PART 2 does no research: the 2026-11 shortlist is carried forward unchanged and marked unverified.
- **This cycle's M1b (2026-12-06, same session) keeps E's raw fundamental call at DO-NOT-ACTIVATE**, on within-group theme and rate factors. With `shock_overlay = latent` the register would NOT override an ACTIVATE this cycle. The technical line passes (SPY NEUTRAL, VIX NORMAL 21.67, breadth HEALTHY 60.27 as of 2026-12-04), so M1b records Divergence: YES for E. That ordering — dispositions measured before the activation state was used — matches last cycle.

## This screen's own measurement for the Shock Transmission Register (Rev 50)

Over the **67-pair spec-floor population** (252d corr ≥ 0.50, in population, PART 1A), the trailing-60-day log-return correlation has **median 0.7456**, and **23 of 67 (0.343)** pairs sit at ≥ 0.80. Measured as of the **2026-12-04** close. In 53 of 67 pairs the 60d correlation is above the 252d one (35 of 63 last cycle), consistent with November's common-factor selloff lifting within-group correlation. These four figures are logged as `e_corr_median_60d` / `e_corr_share_60d_ge_080` / `e_corr_population_n` / `e_corr_as_of` on this screen's research-screen row for `state.shock_transmission_status`. Rev 53 leaves E's breaker gate undefined (`gate_defined = FALSE`), so the figures are published but trip nothing.

## Cross-strategy conflicts and the E book

**Strategy E's own book is empty**, so the "either leg in the open E book" exclusion removes nothing. `state.current_positions` holds 12 Strategy D tranches (AMZN, DIS, GEV, GOOGL, ISRG, RTX, TSM, UBER) and 14 Strategy B rows. **GEV remains open long in D**, so **VRT/GEV** (0.6894) stays recorded and not advanced. No B-held name is a leg of any measured pair.

## Structurally invalid or compromised pairs

Carried from the 2026-11 edition and **not re-researched this cycle** (router-gated): permanently excluded SYF/DFS, SPR/HWM, JNPR/ANET, EA/TTWO, QRVO/SWKS, WBD/NFLX; PSKY/FOXA not measured; TMUS/CMCSA removed; WDAY/NOW, KMB/PG and IP/PKG rejected (structural) — each still measured in PART 1 for continuity, none advanced.

---

# PART 1 — measured population

All figures were measured this session from **IBKR regular-session daily closes** (`get_price_history`, `step=ONE_DAY`, `outside_rth=false`, `step_count=253`). **IBKR returned 252 bars (2025-12-04 → 2026-12-04) for most tickers and 253 for a few**, so almost every pair has **251 aligned daily log returns — one short of the 252-day spec.** This is the feed's response to the same request shape that returned 253 last cycle; it is recorded, not padded. F/GM has 250 (GM is missing its 2026-11-16 bar). Pearson correlation is on log returns over the aligned dates. Beta is the OLS slope of A's returns on B's. Vol is annualised ×√252. **1M = 2026-10-30 → 2026-12-04**, anchored to the November screen's last close. **3M = 2026-09-04 → 2026-12-04.** Spread = A's total return minus B's, in percentage points. **171 tickers and 87 pairs were measured** (the November universe, unchanged, plus the eight D names for M3's correlation recompute). Six sequential bar workers pulled the data (one at a time, under the IBKR pacing rule).

**Layer-1 population rail (mechanical, a cost bound):** same 6-digit GICS industry, 252-day correlation ≥ 0.30, large-cap with adequate ADV, and both legs reported earnings or filed a 10-Q/10-K within 90 days (on or after **2026-09-07**).
**Spec floor (mechanical, derived from Strategy E's spec_hash-frozen Entry criterion 3):** 252-day correlation ≥ 0.50 to be eligible to advance.

**Population this cycle: 83 pairs clear the rail.** 67 are above the spec floor and 16 sit in the 0.30–0.49 context band. **Out of population:** 2 pairs on the recency gate (PART 1C) and 2 withheld on data quality (PART 1D). **No measured pair falls below the 0.30 rail on correlation alone.** The thinnest leg is KBH (30-day $ADV ≈ $27.7M); every leg clears the ADV floor used in prior editions.

**Crossings of the 0.50 floor since November** (none is rounded):
- **Up:** **AAP/ORLY 0.5313** (after four consecutive readings within 0.01 below), **BMY/MRK 0.5150**, **INTC/TXN 0.5011** (carrying a −48.1pp 3M spread from INTC's 10-30 collapse).
- **Down:** **CVS/CI 0.4497** (was 0.5222; it re-enters the population on CI's recency gate this cycle, but below the floor).
- **Hedge breakdown inside the eligible set:** **LII/TT** 60d **0.1969**, below E's own 0.3 correlation-breakdown exit for the second cycle. CMI/PCAR's 60d recovered to 0.3911 (0.2745 last cycle).

## The 90-day recency gate — SEC EDGAR primary filings, 171 of 171 resolved

The gate ran on **SEC EDGAR's submissions API** (one scripted `curl` batch, `company_tickers.json` + `data.sec.gov/submissions/`). For each ticker the date taken is the later of its latest 10-Q/10-K and its latest 8-K carrying **Item 2.02**. **Result: 168 PASS, 3 FAIL, 0 UNRESOLVED.**
- **FAIL: TOL** (latest 10-Q 2026-08-28, Item 2.02 8-K 2026-08-18 — its FQ4 report is due in December), **SPOT** (a foreign private issuer: 6-K 2026-10-22, no 10-Q), **TSM** (6-K filer; not a pair leg, measured only for M3). Cost this cycle: **TOL/NVR** (0.7327) and **LYV/SPOT** drop out.
- **All six of November's timing failures are back in population** (SWKS's pair is gone; VRSK, SWK, LYV, CI, BEN all reported in early November). So **EFX/VRSK, SWK/ITW, BEN/TROW and CVS/CI** re-enter (CVS/CI below the floor).
- **Closest PASSes:** AVGO (2026-09-10), GIS (09-23), CAG (09-30).

## Data integrity — five checks, all on the full population

1. **Swap detector** (no two tickers may share a close series): **CLEAN**, across all 171.
2. **Frozen / stale-print detector.** Two hits. **FITB** again returns 53.42 for the 2026-06-08 → 06-16 run and is missing the 2026-06-11 bar — the same defect for a fourth consecutive pull, so **FITB/HBAN stays withheld** (it would read 0.8779). **NEW: TRV** returns flat zero-volume bars (open = high = low = close) on **2026-11-30 (403.64)** and **2026-12-01 (400.06)** — placeholders, not trades, inside the 1M and 60d windows. **TRV/CB is withheld on data quality this cycle** (it would read 0.7396 / 60d 0.7819); re-pull next cycle.
3. **Missing bar:** **GM** lacks 2026-11-16, so F/GM is computed on 250 aligned returns.
4. **Population-wide cross-edition anchor check.** Every one of the **164** pair tickers' **2026-10-30 close** in this pull was compared against the `Last` closes the November edition recorded from its own independent pull. **164 of 164 match.** This is this cycle's transcription audit; no separate re-pull worker was run.
5. **Single-day jumps > 25%.** Nine hits, all real: the eight known event dates (SNOW +36.5% 05-28, MRVL +32.5% 06-02, DELL +32.8% 05-29, DY +25.8% 05-27, NXPI +25.5% 04-29, MOH −25.5% 02-06, NOW −26.9% 10-29, INTC −28.6% 10-30) and one new: **NVDA +31.5% on 2026-11-23** (after −14% the prior session; the CEO reinstatement). FDX, BDX, KLAC and NOW carry back-adjusted histories (spin/split adjustments); returns are valid.

## PART 1A — ABOVE the 0.50 spec floor (67 pairs, eligible to advance)

### Technology

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 452020 Tech Hardware | WDC/STX | 0.9145 | 0.9750 | 0.9760 | 85.54% | 80.16% | 1.96 | 3.57 | 315.64 | 543.12 |
| 453010 Semi Equip | LRCX/KLAC | 0.8958 | 0.9514 | 0.9507 | 72.20% | 68.03% | -10.06 | -14.60 | 196.5 | 145.65 |
| 451030 Software | PANW/CRWD | 0.8556 | 0.8794 | 0.7791 | 54.34% | 59.68% | 20.79 | 14.58 | 466.61 | 267.31 |
| 453010 Semis | MCHP/ADI | 0.8075 | 0.8133 | 0.9444 | 54.30% | 46.43% | -3.12 | -12.38 | 62.5 | 350.09 |
| 453010 Semi Equip | TER/AMAT | 0.8024 | 0.8798 | 0.9875 | 82.28% | 66.85% | 3.43 | -4.74 | 235.6 | 321.6 |
| 453010 Semis | ON/NXPI | 0.7536 | 0.8563 | 0.9968 | 67.13% | 50.75% | -10.83 | -28.63 | 66.39 | 268.6 |
| 451030 Software | WDAY/NOW | 0.6953 | 0.5089 | 0.5511 | 53.30% | 67.25% | 7.37 | 28.84 | 173.52 | 84.46 |
| 451030 Software | FTNT/CRWD | 0.6735 | 0.5804 | 0.5849 | 51.83% | 59.68% | 24.25 | -11.39 | 178.25 | 267.31 |
| 451030 Software | MDB/SNOW | 0.6259 | 0.6318 | 0.7340 | 74.83% | 63.82% | -22.10 | -16.42 | 260.09 | 293.19 |
| 453010 Semis | MRVL/AVGO | 0.5793 | 0.7643 | 0.9998 | 87.51% | 50.70% | -19.92 | -20.67 | 151.91 | 317.18 |
| 453010 Semis | AMD/NVDA | 0.5103 | 0.5570 | 0.7674 | 76.54% | 50.90% | 21.54 | 34.21 | 451.14 | 138.81 |

### Financials

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 401010 Banks | USB/PNC | 0.8933 | 0.9246 | 0.9298 | 22.47% | 21.58% | 2.01 | 2.85 | 56.72 | 212.82 |
| 401010 Banks | RF/KEY | 0.8885 | 0.9324 | 0.9008 | 23.36% | 23.04% | 1.51 | 0.23 | 26.43 | 19.22 |
| 401010 Banks | TFC/MTB | 0.8546 | 0.8808 | 0.9744 | 24.10% | 21.14% | 0.71 | 2.96 | 46.1 | 206.98 |
| 402030 Capital Markets | STT/BNY | 0.8203 | 0.8820 | 0.9200 | 25.22% | 22.48% | -3.22 | -4.65 | 163.19 | 146.14 |
| 402020 Consumer Finance | COF/AXP | 0.7505 | 0.6840 | 0.8986 | 31.03% | 25.92% | -10.40 | -14.11 | 177.09 | 309.04 |
| 403010 Insurance | ALL/PGR | 0.7239 | 0.7783 | 0.6801 | 26.19% | 27.87% | 3.81 | -1.65 | 267.39 | 229.16 |
| 403010 Insurance | MET/PRU | 0.7150 | 0.7659 | 0.7197 | 23.90% | 23.75% | -2.86 | 4.26 | 99.53 | 119.21 |
| 402010 Capital Markets | RJF/LPLA | 0.6976 | 0.5885 | 0.4445 | 25.51% | 40.04% | 6.91 | 14.93 | 161.64 | 272.11 |
| 401010 Banks | WFC/C | 0.6736 | 0.7452 | 0.5832 | 26.09% | 30.13% | 1.56 | 4.92 | 80.59 | 116.59 |
| 403010 Insurance | AIG/HIG | 0.5624 | 0.6438 | 0.6675 | 23.96% | 20.19% | -3.43 | 8.12 | 80.25 | 134.47 |

### Energy/Materials/Utilities

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 151010 Chemicals | DOW/LYB | 0.9072 | 0.9051 | 0.8842 | 40.87% | 41.93% | 4.16 | 12.81 | 29.44 | 55.38 |
| 101020 E&P | DVN/EOG | 0.8695 | 0.9042 | 1.0446 | 36.62% | 30.48% | -6.97 | -12.55 | 43.59 | 149.91 |
| 101020 E&P | APA/FANG | 0.8214 | 0.8655 | 1.0872 | 44.82% | 33.86% | -0.11 | 14.51 | 45.36 | 182.37 |
| 151010 Chemicals | PPG/SHW | 0.7681 | 0.7299 | 0.8173 | 31.22% | 29.34% | -4.03 | 2.85 | 125.44 | 362.5 |
| 151030 Packaging | IP/PKG | 0.7475 | 0.6158 | 1.1906 | 44.02% | 27.64% | -6.31 | -16.36 | 32.73 | 247.32 |
| 101010 Energy Equip | HAL/SLB | 0.7443 | 0.8359 | 0.6804 | 33.44% | 36.58% | -2.59 | 1.19 | 31.66 | 48.43 |
| 551010 Utilities | EXC/AEP | 0.7312 | 0.7044 | 0.7820 | 19.71% | 18.43% | -0.03 | 1.16 | 45.96 | 129.68 |
| 101010 Energy Equip | HAL/BKR | 0.6239 | 0.6434 | 0.5811 | 33.44% | 35.90% | -1.03 | 8.38 | 31.66 | 48.91 |
| 151040 Metals | CLF/NUE | 0.6142 | 0.6872 | 1.2329 | 66.93% | 33.34% | -16.67 | -9.89 | 11.89 | 274.16 |
| 151010 Chemicals | EMN/CE | 0.5603 | 0.4136 | 0.3515 | 30.90% | 49.26% | -4.39 | -20.39 | 61.17 | 47.49 |

### Consumer

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 252010 Homebuilders | KBH/DHI | 0.8601 | 0.8821 | 0.9630 | 40.60% | 36.26% | -5.36 | -15.70 | 46.56 | 149.62 |
| 302020 Food | CAG/GIS | 0.8265 | 0.8904 | 0.8786 | 33.35% | 31.37% | 1.86 | 6.22 | 14.51 | 33.51 |
| 253020 Hotels | H/MAR | 0.7536 | 0.7790 | 0.9520 | 33.37% | 26.42% | 0.32 | -10.02 | 191.88 | 423.03 |
| 255030 Broadline Retail | DLTR/DG | 0.6781 | 0.7772 | 0.8092 | 43.75% | 36.66% | 9.72 | 12.56 | 152.82 | 138.17 |
| 303010 Household Prod | KMB/PG | 0.6470 | 0.7568 | 0.7864 | 25.33% | 20.84% | -7.16 | -15.52 | 109.77 | 175.88 |
| 255040 Specialty Retail | ROST/TJX | 0.6272 | 0.6842 | 0.7181 | 27.92% | 24.39% | -9.13 | -16.23 | 205.03 | 138.83 |
| 251020 Automobiles | F/GM | 0.6104 | 0.7387 | 0.6529 | 37.31% | 34.88% | 1.24 | -14.22 | 11.98 | 84.39 |
| 303010 Household Prod | CLX/CHD | 0.6007 | 0.6071 | 0.9034 | 33.46% | 22.25% | 21.51 | 5.16 | 112.71 | 114.27 |

### Industrials

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 202020 Prof Services | EFX/TRU | 0.8677 | 0.8761 | 0.8449 | 41.85% | 42.98% | -3.84 | 4.19 | 178.77 | 77.31 |
| 203020 Airlines | AAL/DAL | 0.8563 | 0.9227 | 1.0543 | 47.52% | 38.59% | -6.73 | -10.63 | 12.26 | 83.38 |
| 201040 Electrical Equip | VRT/NVT | 0.7750 | 0.8920 | 1.0031 | 73.30% | 56.63% | -6.59 | -3.56 | 191.54 | 112.09 |
| 203040 Ground Transport | XPO/ODFL | 0.7598 | 0.7252 | 0.8182 | 40.66% | 37.76% | 0.46 | 6.07 | 200.72 | 181.92 |
| 201030 Constr&Eng | MTZ/PWR | 0.7556 | 0.7877 | 0.8982 | 61.49% | 51.72% | -8.18 | -28.54 | 181.06 | 654.85 |
| 201010 Aero&Defense | NOC/LMT | 0.7244 | 0.7363 | 0.6748 | 28.97% | 31.09% | 6.79 | -5.44 | 586.8 | 627.11 |
| 203010 Air Freight | FDX/UPS | 0.6929 | 0.8280 | 0.6599 | 28.59% | 30.02% | -6.51 | -15.89 | 324.28 | 119.1 |
| 201040 Electrical Equip | VRT/GEV | 0.6894 | 0.8067 | 0.9004 | 73.30% | 56.13% | -9.14 | -15.08 | 191.54 | 785.17 |
| 201060 Machinery | DOV/IR | 0.6823 | 0.7314 | 0.5268 | 26.30% | 34.06% | -8.14 | -5.62 | 211.12 | 87.87 |
| 201040 Electrical Equip | HUBB/NVT | 0.6683 | 0.7456 | 0.3977 | 33.71% | 56.63% | 15.86 | 24.28 | 442.85 | 112.09 |
| 201030 Constr&Eng | DY/EME | 0.6506 | 0.7397 | 0.8626 | 58.60% | 44.20% | -15.92 | -26.14 | 188.18 | 669.82 |
| 201040 Electrical Equip | VRT/HUBB | 0.6255 | 0.6956 | 1.3603 | 73.30% | 33.71% | -22.45 | -27.84 | 191.54 | 442.85 |
| 201030 Constr&Eng | ACM/J | 0.5300 | 0.4608 | 0.6201 | 38.44% | 32.86% | 35.47 | 23.08 | 86.14 | 155.44 |
| 201020 Bldg Products | LII/TT | 0.5179 | 0.1969 | 0.7227 | 43.19% | 30.95% | 3.98 | -0.03 | 368.14 | 422.35 |
| 201060 Machinery | CMI/PCAR | 0.5113 | 0.3911 | 0.7241 | 38.17% | 26.95% | -22.77 | -11.98 | 444.05 | 113.69 |
| 201010 Aero&Defense | TXT/GD | 0.5053 | 0.6552 | 0.6418 | 29.21% | 23.00% | -4.03 | 0.41 | 83.29 | 377.11 |

### Health Care

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 352030 Life Sci Tools | RVTY/TMO | 0.7099 | 0.7802 | 0.9367 | 40.06% | 30.36% | -0.94 | 5.96 | 157.53 | 705.92 |
| 351020 HCDistributors | COR/MCK | 0.7000 | 0.7273 | 0.7434 | 32.78% | 30.86% | 0.49 | -9.84 | 358.81 | 1073.8 |
| 351020 Managed Care | ELV/UNH | 0.6924 | 0.7319 | 0.6742 | 36.54% | 37.53% | 3.60 | 4.26 | 388.96 | 362.16 |
| 351010 HCEquipment | ZBH/SYK | 0.6559 | 0.8236 | 0.6446 | 32.49% | 33.06% | 7.14 | 6.99 | 109.18 | 316.29 |
| 201060 Machinery | SWK/ITW | 0.6278 | 0.5889 | 1.0785 | 37.73% | 21.96% | 2.46 | 5.85 | 109.58 | 288.23 |
| 351020 Managed Care | CNC/MOH | 0.5884 | 0.8174 | 0.5095 | 46.55% | 53.76% | -9.71 | -9.79 | 65.27 | 215.15 |
| 352010 Biotech | GILD/AMGN | 0.5850 | 0.7731 | 0.5426 | 27.35% | 29.48% | -1.67 | 4.84 | 174.92 | 485.35 |
| 402030 Capital Markets | BEN/TROW | 0.5665 | 0.7461 | 0.6531 | 29.36% | 25.46% | 7.44 | 3.22 | 34.14 | 104.38 |
| 202020 Prof Services | EFX/VRSK | 0.5459 | 0.5882 | 0.6242 | 41.85% | 36.60% | -6.33 | -8.03 | 178.77 | 202.52 |
| 255040 Specialty Retail | AAP/ORLY | 0.5313 | 0.6241 | 1.1763 | 57.80% | 26.11% | -8.07 | -6.33 | 42.98 | 91.07 |
| 352020 Pharma | BMY/MRK | 0.5150 | 0.6454 | 0.4775 | 27.22% | 29.35% | 7.16 | 0.93 | 64.88 | 144.56 |
| 453010 Semis | INTC/TXN | 0.5011 | 0.5949 | 0.9178 | 87.14% | 47.59% | -4.83 | -48.11 | 58.51 | 282.19 |

## PART 1B — 0.30–0.49 band, BELOW the spec floor (16 pairs) — context / SL1 ideation only

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 351010 HCEquipment | BAX/BDX | 0.4891 | 0.3169 | 0.8000 | 42.29% | 25.85% | 5.57 | -14.91 | 26.57 | 217.58 |
| 201020 Bldg Products | MAS/CARR | 0.4855 | 0.4287 | 0.4926 | 36.26% | 35.74% | 4.55 | 27.10 | 87.93 | 56.04 |
| 352020 Pharma | PFE/LLY | 0.4767 | 0.7075 | 0.2931 | 21.46% | 34.90% | -5.90 | -22.46 | 28.86 | 1424.07 |
| 201060 Machinery | CR/ITW | 0.4621 | 0.4275 | 0.7412 | 35.23% | 21.96% | 11.88 | 4.89 | 228.42 | 288.23 |
| 351010 HCEquipment | MDT/BSX | 0.4587 | 0.4123 | 0.2826 | 25.43% | 41.27% | -9.69 | 5.80 | 94.06 | 44.97 |
| 351010 HCEquipment | PODD/DXCM | 0.4537 | 0.5108 | 0.5067 | 46.32% | 41.48% | 0.80 | 7.75 | 133.11 | 72.52 |
| 351020 Managed Care | CVS/CI | 0.4497 | 0.2522 | 0.5861 | 35.06% | 26.91% | 3.53 | -7.97 | 86.05 | 273.82 |
| 452020 Tech Hardware | DELL/STX | 0.4413 | 0.6795 | 0.4551 | 82.66% | 80.16% | -0.55 | 3.81 | 355.17 | 543.12 |
| 302010 Beverages | KDP/MNST | 0.4333 | 0.4871 | 0.4579 | 28.23% | 26.72% | 2.73 | 4.85 | 35.16 | 45.15 |
| 352010 Biotech | BIIB/VRTX | 0.4114 | 0.2329 | 0.5239 | 38.38% | 30.13% | 20.96 | 36.33 | 301.54 | 547.34 |
| 253020 Restaurants | YUM/QSR | 0.3912 | 0.6782 | 0.3822 | 24.30% | 24.88% | -3.11 | 11.07 | 168.6 | 80.81 |
| 452020 Tech Hardware | HPQ/DELL | 0.3899 | 0.2566 | 0.2243 | 47.56% | 82.66% | 25.74 | 28.74 | 31.5 | 355.17 |
| 253020 Restaurants | SBUX/CMG | 0.3783 | 0.4447 | 0.2591 | 27.29% | 39.84% | -15.70 | 0.12 | 109.37 | 38.65 |
| 352030 Life Sci Tools | ILMN/DHR | 0.3703 | 0.5780 | 0.6049 | 50.43% | 30.87% | -10.85 | -15.43 | 210.75 | 232.6 |
| 402030 Capital Markets | NDAQ/CME | 0.3698 | 0.4913 | 0.4243 | 28.96% | 25.23% | -0.66 | 1.26 | 111.24 | 319.43 |
| 551010 Utilities | PCG/NEE | 0.3077 | 0.2216 | 0.5261 | 36.10% | 21.11% | 6.09 | -2.92 | 14.57 | 87.44 |

## PART 1C — OUT OF POPULATION on the 90-day recency gate (2 pairs; measured, shown for continuity)

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 252010 Homebuilders | TOL/NVR | 0.7327 | 0.8278 | 0.8430 | 35.04% | 30.46% | 4.62 | 12.73 | 145.56 | 5667.34 |
| 502020 Media | LYV/SPOT | 0.2059 | 0.3079 | 0.1241 | 28.04% | 46.52% | 1.49 | -5.78 | 191.65 | 630.52 |

## PART 1D — measured but WITHHELD on data quality (2 pairs)

| GICS | Pair (A/B) | 252d | 60d | beta | vol A | vol B | 1M spr | 3M spr | Last A | Last B |
|---|---|---|---|---|---|---|---|---|---|---|
| 403010 Insurance | TRV/CB | 0.7396 | 0.7819 | 0.7854 | 20.84% | 19.62% | -0.71 | -0.06 | 407.72 | 377.29 |
| 401010 Banks | FITB/HBAN | 0.8779 | 0.9163 | 0.8407 | 25.29% | 26.41% | 1.42 | 6.39 | 49.58 | 14.3 |

## PART 1B notes — the three sub-floor pairs recorded

Per §19 the 0.50 bar **derives from** Strategy E's spec_hash-frozen Entry criterion 3 and is not a screen tune. Sub-floor pairs are recorded `below_spec_floor=true` as SL1 ideation evidence only and are **never** entry candidates. The cap is 3 per call, and these are the same three pairs as the fields-JSON `passed` sub-floor items.

| Pair | 252d | 60d | Why it is recorded |
|---|---|---|---|
| **BAX/BDX** (351010) | **0.4891** | 0.3169 | **Third cycle recorded; closest miss.** The hedge sits just above E's 0.3 breakdown line while the 3M spread is −14.9pp against BAX — a divergence on a dissolving hedge. |
| **MAS/CARR** (201020) | **0.4855** | 0.4287 | Second-closest miss, with a +27.1pp 3M spread in MAS's favour. |
| **PFE/LLY** (352020) | **0.4767** | 0.7075 | 60d correlation far above 252d (0.71 vs 0.48) with a −22.5pp 3M spread: the GLP-1 / obesity factor still sorting the group. |

## PART 1E — reconciliation of the 2026-11 shortlist

| Prior pair | Prior tier | Status | Reason |
|---|---|---|---|
| **MCHP/ADI** (0.8075) | TOP-3 #1 | **CARRIED, router-gated, unverified** | Still above the floor (60d 0.8133, up from 0.7741). Spread −3.12pp 1M, −12.38pp 3M. Its decision point (MCHP FQ2, 2026-11-05) has passed and was NOT read this cycle (no research while gated). |

**Watch list carried from 2026-11 (not re-researched):** ACM/J (1M +35.5pp, now the largest 1M spread in the eligible population, with 60d 0.461 — the hedge is weakening), ON/NXPI (−28.6pp 3M), AMD/NVDA (+34.2pp 3M; NVDA's 11-23 jump), CLX/CHD (+21.5pp 1M), RVTY/TMO, WDAY/NOW (+28.8pp 3M).

---

# PART 2 — CARRIED FORWARD FROM 2026-11, router-gated, not re-researched

**Carry-forward note (2026-12-06).** E is GATED this run (`state.current_regime` `STRATEGY_ACTIVATION` E = `DO-NOT-ACTIVATE — PENDING div-E-202612-1`), so per the ROUTER-GATED SCAN RULE no PART 2 research was done: no narrative read, no web call, no sub-agent. The text below is the 2026-11 edition's PART 2, copied unchanged so a re-enable has candidates at once. **Its tiers, readings, dates and figures are as of 2026-11-01 and are unverified until a thesis re-validates them.** Pair-level re-measurement for every pair named below is in this run's PART 1 tables. Drop test applied: every pair named below is still measured in PART 1, and no leg is in the open E book (E holds nothing), so nothing was dropped. The one shortlisted pair, **MCHP/ADI, remains above the floor at 0.8075** (60d 0.8133; spread −3.12pp 1M, −12.38pp 3M as of 2026-12-04). Its stated decision point, MCHP FQ2 on 2026-11-05, has PASSED and was not re-read this cycle — the carried TOP-3 #1 tier is therefore stale and must be re-validated before any use.

---

## (carried text, 2026-11-01) Ranked shortlist of divergence theses (public-information-only)

**How this ranking was produced.** October's four pairs were reconciled against dated public evidence (PART 1E). Eighteen further pairs were researched from public sources by five research workers: the largest 1M/3M spreads in the eligible population, the four new floor-crossers, and two prior rejects whose spread moved materially. In total the workers made **78 metered calls (57 web_search, 12 web_fetch, 9 Tavily basic search)** plus 24 off-ledger SEC EDGAR requests. **This is a Q3-earnings month, so most legs had already printed by 2026-10-31.** That produced unusually decisive evidence, and it ran overwhelmingly one way: **most measured divergences this cycle are EARNED, closed by prints that moved fundamentals.** Short-interest/borrow data was **not retrievable for any short leg**. Several stock-reaction and consensus figures are aggregator-sourced and flagged as such.

**Tier coding.** TOP-3 = highest priority for M4. REST = advanced with a stated caveat. **One pair advances this cycle.** The shortlist is shorter than October's because the evidence is better, not because the screen tightened. The "up to 10" cap is a ceiling, and nothing else cleared the narrative-over-fundamental bar.

### 1) Long MCHP / Short ADI — Semiconductors (453010) — **TOP-3 #1 (carry-forward, third consecutive cycle)**
- **(a) L/S.** **ADI = leader/short** (417.11). **MCHP = laggard/long** (77.34). Both are analog/mixed-signal on the same industrial/auto/data-center upcycle.
- **(b) Divergence thesis.** Corr **0.8028**, 60d **0.7741**, still the best hedge among researched candidates, though it eased from 0.8259. Beta 1.0855; vols 49.4% / 36.5%, so beta-adjusted sizing is required. Spread **−5.70pp 1M, −9.42pp 3M**. Neither company has reported since August:
  - **MCHP FQ1** (2026-08-06, issuer exhibit 99.1 opened): sales +38% y/y, non-GAAP EPS $0.76 against a $0.67–0.71 guide, book-to-bill "well above 1". FQ2 guide **$1.589–1.618B revenue, 66–67% GM**.
  - **ADI FQ3** (2026-08-19, exhibit opened): a record $4.02B (+40%), Q4 guide $4.3B.
  - **No MCHP-specific negative event and no October analyst action on either leg was found.** The widening is consistent with sentiment and beta (the October AI-capex/semis selloff hit the higher-vol leg harder) rather than fundamentals. That is the narrative-outpacing-fundamental shape. It is **inferred from the absence of a found driver, not measured.**
- **(c) Reconvergence indicators.** (i) **MCHP FQ2 FY27 — 2026-11-05, 5pm ET**, from Microchip's IR events calendar entry seen in a search result; the page itself was not opened, so the date is *near*-issuer-confirmed. The direct test: delivery against the $1.589–1.618B / 66–67% GM guide, plus FQ3 guide and inventory-day commentary. (ii) **ADI FQ4 — ESTIMATE ~2026-11-24.** (iii) Qualitative book-to-bill/channel language from both. Neither discloses a numeric book-to-bill, so this is directional only.
- **(d) Borrow/cost fit.** No short-interest data was retrieved. ADI is a ~$613M/day (30-day $ADV) mega-cap with no evidence of special borrow, so GC is presumed (ESTIMATE, re-quote at execution). At GC over a 1–6 month hold, financing is ~0.1–0.25% of notional, far inside criterion 5's 15%-of-expected-return ceiling.
- **(e) Execution.** Individual stocks on both legs. 30-day $ADV: MCHP ~$279M, ADI ~$613M.
- **(f) Tier: TOP-3 #1, conviction 45.** **Honest risk:**
  - The 11-05 print is a **binary event on the long leg**, with no S-leg catalyst for ~3 weeks after it. An entry staged ahead of 11-05 is a directional MCHP earnings bet in pair clothing.
  - **M4/D2 should treat 11-05 as the decision point, not the entry point.** If MCHP meets or beats its guide and the spread does not close, the thesis strengthens. A guide miss would make the divergence earned and decline the pair.
  - ADI's structurally higher margin (72.5% GM) and AI-data-center mix justify part of its premium.
  - This is the pair's third cycle on the shortlist, and the September "half-realised" reconvergence proved temporary.

---

## Considered and NOT advanced (researched this cycle)

| Pair | 252d | Why not |
|---|---|---|
| **FTNT/CRWD** (451030) | 0.6805 | **Earned.** FTNT Q3 (10-28): revenue $2.08B, +20% (from +26%); product growth +37% from +52%; **FY services guide cut** to $5.15–5.17B. The stock fell ~20–23% on 10-29 after a ~132% YTD run. BofA downgraded to Neutral (PT $220 → $140) on demand pull-forward, and Jefferies cut its PT to $145. Estimate cuts are still coming. Biggest eligible 3M spread (−47.2pp), with no narrative component found. |
| **WDAY/NOW** (451030) | 0.6947 | **Narrative, but structurally unfit.** NOW Q3 (10-28) beat on subscription revenue ($3.99B) and raised its FY subscription guide. Q4 cRPO was guided at 18.5% (a slowdown). The stock's **record ~27% one-day drop** after a ~60% run reads as AI-disruption narrative more than fundamentals. That would make NOW the long and **WDAY the short**, and WDAY carries the unconfirmed Silver Lake take-private (above). The 60d hedge has also collapsed to **0.4564**. Rejected on structure. Re-open if the WDAY bid is formally abandoned or signed. |
| **ON/NXPI** (453010) | 0.7255 | **Partly earned; event-pending.** ON amended its pending **Synaptics** acquisition to **$123/share cash (~$5.7B)** after an unsolicited third-party bid (8-K 2026-10-01, opened), with Morgan Stanley debt financing and a mid-2027 close. That leverage and dilution explain much of the −25.5pp 3M lag. NXPI (8-K 10-27) guided Q4 slightly below consensus. **ON reports 2026-11-02 after close** (onsemi release via wire copies). Revisit next cycle. A pending leveraged acquisition on the long leg is not a clean narrative gap. |
| **MRVL/AVGO** (453010) | 0.5276 | **Rumour-driven.** MRVL fell ~13% intraday on 10-29 on reports of "advanced talks" to acquire Lumentum (unnamed sources, no price or financing). This is acquirer-discount risk on a rumour, which E's public-provenance rule cannot underwrite. The −17% over 10-09..10-16 had no company news, and MRVL's 10-06 investor day raised its FY28 outlook (~$20B). The hedge is weak (60d 0.4822, below 252d). Reassess once the deal is announced or denied. |
| **AMD/NVDA** (453010) | 0.5345 (NEW above floor) | **Not a laggard on the 3M horizon** (AMD +4.08pp 3M), and the hedge is borderline. AMD's −7.09pp 1M is an AI-trade selloff with no company news (−5.7% on 10-14). **AMD reports 2026-11-03** and NVDA 2026-11-17, both issuer-announced dates seen via search. That is a binary print two sessions out. First month above the floor after five below: record and watch whether it holds. |
| **ACM/J** (201030) | 0.5915 | **Watch, not advance.** ACM's −27.1pp 3M lag traces to its FQ3 (2026-08-10): a **$337M pre-tax charge on one delayed Construction Management project** (net loss $84M), with the ex-charge adj-EPS guide ($5.90–6.10) described as maintained. A one-project charge priced as a franchise de-rating is the right shape for E. But the evidence is snippet-level, the stock-reaction figures conflict (−8.5% vs −16.7%), the FQ4 date is not issuer-announced (mid-Nov ESTIMATE), and ACM is the thinnest leg (~$36.5M/day). **Strongest candidate to advance next cycle** if the FQ4 print confirms the ex-charge guide. |
| **RVTY/TMO** (352030) | 0.6947 | **Event-pending.** TMO Q3 (8-K 10-21): adj-EPS $6.68 against $6.40 (~$0.15 tariff refunds), guide raised. **RVTY reports 2026-11-03 pre-market** (Business Wire headline seen via search). The +18.2pp 3M RVTY lead accrued in Aug–Sep (1M −0.56pp), so a short-RVTY idea rests entirely on that print. An unexplained Form 25-NSE on RVTY's EDGAR record (2026-07-20) was noted and not investigated. |
| **DY/EME** (201030) | 0.5615 | **D2's 2026-09-03 NO-GO stands, reinforced.** EME Q3 (8-K 10-29, opened): non-GAAP EPS $9.60, RPO a record $18.57B (+47%), FY EPS guide **raised** to $34.50–35.50, +$500M buyback. DY: nothing new in October; FQ3 ~11-18 (ESTIMATE). The −28.4pp 3M gap is earned by the leader. |
| **TRV/CB**, **MTZ/PWR**, **MDB/SNOW** | 0.7304 / 0.7101 / 0.6158 | October shortlist pairs, dropped. See PART 1E. |
| **PANW/CRWD** (451030) | 0.8559 | Resolved against PANW in September. No October fundamental event on either leg. The 1M spread narrowed (−2.50pp). PANW FQ1 ~11-13 (ESTIMATE). |
| **ELV/UNH** (351020) | 0.6715 | **Both beat and raised.** UNH (10-13): adj-EPS $4.69 against ~$4.12, FY ≥ $20.50, with $610M of favourable reserve development. ELV (10-21): $6.99 against ~$4.71, including a $1.85 non-operating benefit, FY ≥ $29. Its 2027 baseline is ≥ $26.75 and MA membership is shrinking. 60d 0.5041. No clean gap. |
| **KBH/DHI** (252010) | 0.8588 | **Both deteriorating; no idiosyncratic catalyst.** DHI FQ4 (10-29): EPS $2.67, a miss; orders −7%; FY27 guide below FY26. KBH last reported 09-22 (orders −12%, GM 16.5%), with FQ4 ~mid-Dec (ESTIMATE). |
| **IP/PKG** (151030) | 0.7197 | Structurally contaminated: pending EMEA/DS Smith separation, and a Q3 sales miss with a $1.38B impairment (see table above). PKG beat (adj-EPS $3.04). |
| **CLX/CHD** (303010) | 0.5776 | Earned, after April's guide cut. **CLX reports Q1 FY27 2026-11-02** (consensus ~$1.07), with management flagging a slow quarter on Kingsford timing. Revisit. |
| **F/GM** (251020) | 0.5900 | Both printed. GM (10-20): EBIT-adj $4.1B, FY $14.5–15.5B, $20B buyback, stock ~−6% on implied Q4. Ford (~10-28): a beat, FY adj-EBIT $10.5–11B, 2027 flat. Partly earned, with no dated catalyst. |
| **PPG/SHW** (151010) | 0.7238 | Earned. SHW Q3 (10-27): adj-EPS $3.63, a miss, GM 47.8% against 49.2%. PPG: organic +5%, adj-EPS $2.25. 60d 0.5767. |
| **CLF/NUE** (151040) | 0.5951 | Earned. CLF adj-EBITDA $612M against a $575M guide, Q4 ~$715M. NUE EPS $5.80. |
| **KMB/PG** | 0.5592 | Structural (pending Kenvue). |
| **VRT/GEV** | 0.6351 | Cross-strategy: GEV is open long in the D book. |
| **LII/TT**, **CMI/PCAR** | 0.5304 / 0.5059 | 60d correlation 0.1235 / 0.2745, below E's own 0.3 breakdown exit. |
| **APA/FANG** (101020) | 0.7968 | Not re-researched. The +37.0pp 3M APA lead in an acute Middle-East oil shock is the commodity-bet-in-pair-clothing failure mode October named (international/Brent vs Permian WTI). Unchanged rejection. |

All other PART 1A pairs: no narrative-versus-fundamental divergence case was identified this cycle (spreads in the table).

---

## Tier summary and ordering

**TOP-3:** §1 MCHP/ADI (corr 0.8028; MCHP FQ2 **2026-11-05**, near-issuer-confirmed).
**REST:** none.

Total shortlist: **1 pair**, carried forward. **Three of October's four were dropped:** MDB/SNOW realised on price, CB/TRV resolved against the thesis at TRV's 10-16 print, and MTZ/PWR earned at the 10-29 prints. **Watch for December** (each has a dated print within ~2 weeks): ACM/J (AECOM FQ4 ~mid-Nov, ESTIMATE), ON/NXPI (ON 11-02), RVTY/TMO (RVTY 11-03), AMD/NVDA (AMD 11-03), CLX/CHD (CLX 11-02). WDAY/NOW is also on watch, contingent on the WDAY take-private resolving.

**Ordering for M4 by reconvergence-indicator proximity:** §1 MCHP/ADI (MCHP 2026-11-05).

**Execution disposition.** Both legs clear ADV by a wide margin. Borrow was **not verified** and must be re-quoted before sizing. What stands between this pair and a live entry is **E's binding DO-NOT-ACTIVATE**: M1b 2026-11 keeps the fundamental call, and the register would override an ACTIVATE. It is not execution, and no longer the technical gate, which now passes.

---

---

## Data-provenance and defect notes

- **Router-gated run.** No Parallel, FMP, Tavily or HF call was made for M2 this cycle; PART 2 is carried text. Metered spend: ZERO (no `ops.web_calls` rows owed for M2).
- **IBKR bar pulls:** 171 tickers, six sequential workers: 166 `search_contracts` and 182 `get_price_history` calls (8 transient `-32400` errors, each re-issued once and recovered), all read-only and unmetered. Contract IDs are in this run's bar files.
- **The 252-return spec is one short this cycle** (251 returns on 252 bars). The same request shape (`step_count=253`) returned 253 bars last cycle; recorded, not padded.
- **FITB's frozen-print defect is stable for a fourth pull**; **TRV's two zero-volume placeholder bars (11-30, 12-01) are new.** Both pairs withheld.
- **SEC EDGAR recency work remains off-ledger** (one scripted batch, 172 HTTPS requests). `ops.web_calls.provider` admits no SEC value; previously referred, not re-filed.
- **GICS labels are inherited** from prior editions and were not re-derived (no GICS connector).
- **Screen record.** One `entry_type='research-screen'` row (screen `pair-divergence`) is logged via `ops.sp_log_decision`, **`events.decision_log` `8d0da2f2-81fc-4f16-b137-ebd59ff44739`**, read back and verified: `surfaced_count` 4 = `ARRAY_LENGTH(passed)` (MCHP/ADI carried + three sub-floor), 68 `rejected_notable` items (every other legacy-rule-passing in-gate pair, including the two withheld pairs), agreement both 1 / ai_only 3 / rule_only 68. It carries the four Rev 50 `e_corr_*` fields (median 0.7456, share 0.343, n 67, as of 2026-12-04) and `fields.screen_mode = 'router-gated'`.
