-- NOT EXECUTED (BigQuery down). Issue verbatim when BigQuery is available.
-- Check first that no row exists for (DATE '2026-12-14', 'TECHNICAL_INPUT', 'EQUITY_BREADTH_PCT'); this VALUES insert has no NOT EXISTS guard.
INSERT INTO `stock-trading-498512.events.regime_events` (as_of_date, scope, key, value, numeric_value, rationale, source_review_ref)
VALUES (
  DATE '2026-12-14',
  'TECHNICAL_INPUT',
  'EQUITY_BREADTH_PCT',
  'Barchart $S5TH',
  NUMERIC '46.91',
  'Source: https://www.barchart.com/stocks/quotes/$S5TH/overview?cb=20261214 via Parallel web_fetch, fetched about 22:40Z (17:40 ET) on Mon 2026-12-14. Figure as published: 46.91 -2.19 (-4.46%) 17:00 ET, headed "Quote Overview for Mon, Dec 14th, 2026"; Previous Close 49.10, equal to the stored 2026-12-11 value. On-page time 17:00 ET is after the 16:00 ET close, so settled. Not an exact repeat of the prior session. Single usable Barchart/EODData source: EODData (same fetch) showed an on-page stamp of 15:50 ET (pre-close, unsettled) and was not used. ChartRow https://chartrow.com/sp500/market-breadth?cb=20261214 stated "as of market close, Dec 11, 2026" (243 of 496 eligible, 49%), one session behind: chartrow_unconfirmed=lag session 2026-12-11; a late re-read (cb=20261214b, about 17:45 ET) still stated Dec 11. Lagged check: ChartRow S-1 (12-11) 243/496; no ChartRow 12-10 count is on record, so the lagged DoD gap cannot be computed (neither confirms nor refutes). MacroMicro not probed (Monday; the weekly re-probe rides on Sunday). Barchart stays primary.',
  'D1 2026-12-14 EQUITY-BREADTH OBSERVATION'
);
