-- NOT EXECUTED (BigQuery down). Issue verbatim when BigQuery is available.
-- Check first that no row exists for (DATE '2026-12-11', 'TECHNICAL_INPUT', 'EQUITY_BREADTH_PCT'); this VALUES insert has no NOT EXISTS guard.
INSERT INTO `stock-trading-498512.events.regime_events` (as_of_date, scope, key, value, numeric_value, rationale, source_review_ref)
VALUES (
  DATE '2026-12-11',
  'TECHNICAL_INPUT',
  'EQUITY_BREADTH_PCT',
  'Barchart $S5TH',
  NUMERIC '49.10',
  'Source: https://www.barchart.com/stocks/quotes/$S5TH/overview?cb=20261213 via Parallel web_fetch, fetched about 22:30Z on Sunday 2026-12-13, two calendar days after the session. Figure as published: 49.10 -1.79 (-3.52%), dated 12/11/26, headed "Quote Overview for Fri, Dec 11th, 2026"; Previous Close 50.89, equal to the stored 2026-12-10 value. The page carried no intraday time stamp; it was read on a weekend after the session closed, so it is not a pre-close snapshot. Not an exact repeat of the prior session. Single usable Barchart/EODData source (EODData not fetched). ChartRow https://chartrow.com/sp500/market-breadth (Parallel web_fetch, cache-busted) states "as of market close, Dec 11, 2026": 243 of 496 eligible (48.99%) above the 200-day MA, the same session. ChartRow two-session change from its last recorded count (Dec 9, 283 of 496 = 57.06%) is -8.07pp against $S5TH -7.78pp (56.88 -> 49.10); chartrow_dod_gap=0.29 over two sessions (no ChartRow 12-10 count on record). MacroMicro weekly Sunday re-probe: HTTP 403, so Barchart stays primary.',
  'D1 2026-12-13 EQUITY-BREADTH OBSERVATION'
);
