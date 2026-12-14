CALL `stock-trading-498512.ops.sp_log_decision_checked`(
  DATE '2026-12-14',  -- in_entry_date
  'research-screen',  -- in_entry_type
  CAST(NULL AS STRING),  -- in_strategy
  CAST(NULL AS STRING),  -- in_ticker
  CAST(NULL AS STRING),  -- in_decision
  CAST(NULL AS STRING),  -- in_conviction
  CAST(NULL AS NUMERIC),  -- in_conviction_pct
  CAST(NULL AS STRING),  -- in_sub_pattern
  CAST(NULL AS STRING),  -- in_theater_check
  'D1 sector-move screen 2026-12-14 (session 2026-12-14, degraded): XLK, XLC surfaced',  -- in_title
  'Sector-move screen for session 2026-12-14, D1 in DEGRADED MODE (row landed late from ops/spikes/bigquery-deauth-2026-12-14-d1-deferred-writes.md). On a broad risk-off day (SPY -1.11%), XLC -1.92% and XLK -1.85% passed on the AI-jitters and hawkish-Fed driver; XLB -1.52% and XLF -1.20% were mostly beta. XLU +0.81% was the only notable gainer, below the rail.',  -- in_body_md
  '{"routine":"D1","screen":"sector-move","target_session":"2026-12-14","population_rail":"any GICS sector ETF close-to-close move >=1% (11 SPDR sector ETFs, IBKR regular-session daily bars) or notable intraday dispersion","legacy_rule":"sector ETF move >=2% (old record-only bar)","selection_rule":"All 11 SPDR sector ETFs measured on IBKR ONE_DAY regular-session bars (outside_rth=false) at the regist'
  'ry contract ids; every 12-11 close matched the 2026-12-13 Daily.md; Layer-2 judgment on the 4 that cleared the 1% rail against SPY -1.11% (697.43) and SPX -1.16% (6,984.49); drivers from the developments leg and the single-name event leg.","rail_tally":4,"universe_measured":11,"surfaced_count":2,"agreement":{"both":0,"ai_only":2,"rule_only":0},"passed":[{"name":"XLK","metric_pct":-1.8453,"prior_cl'
  'ose":156.07,"event_close":153.19,"conviction_pct":45,"reason":"Technology -1.85% against SPY -1.11%: early gains faded as chips sold off (NVDA -3.1%, INTC/TXN/QCOM/KLAC about -5%) on renewed AI-financing worries (Nscale pause, Nvidia 10-Q neocloud warning) and hawkish Fed talk (Musalem: more hikes possible), ahead of Oracle\'s after-close print.","below_spec_floor":false,"legacy_rule_pass":false,"'
  'contract_id":4215230},{"name":"XLC","metric_pct":-1.9193,"prior_close":110.98,"event_close":108.85,"conviction_pct":45,"reason":"Communication services -1.92%, the worst sector: TTWO -9.40% (GTA VI Online delay report), META about -4% and PINS -5.3% on the same AI-jitters and rates tape; mostly index-weight names, but a coherent driver.","below_spec_floor":false,"legacy_rule_pass":false,"contract_'
  'id":322317077}],"rejected_notable":[{"name":"XLB","metric_pct":-1.5243,"prior_close":49.86,"event_close":49.1,"conviction_pct":30,"reason":"Materials -1.52%: copper and gold miners fell after a Wells Fargo copper-forecast cut and a firmer dollar (gold about -$28); only about 0.4pp worse than SPY, so largely beta.","below_spec_floor":false,"legacy_rule_pass":false,"contract_id":4215200},{"name":"XL'
  'F","metric_pct":-1.1968,"prior_close":54.31,"event_close":53.66,"conviction_pct":30,"reason":"Financials -1.20%, close to SPY\'s -1.11%: rate-sensitive selling on hawkish Fed talk; no sector event.","below_spec_floor":false,"legacy_rule_pass":false,"contract_id":4215220}],"below_rail":{"XLV":-0.5907,"XLY":0.1388,"XLP":-0.2576,"XLE":-0.9181,"XLI":-0.8439,"XLU":0.8132,"XLRE":-0.0689},"brent_driver_n'
  'ote":"Brent (BZUSD, provisional same-evening read) 84.53 on 2026-12-14 vs 84.77 on 2026-12-11 (FMP); not a sector driver this session.","run_mode":"DEGRADED (BigQuery de-authed since 2026-12-13; 2nd D1 run)"}',  -- in_fields
  CAST([] AS ARRAY<STRING>),  -- in_refs
  CAST(['D1', 'research-screen', 'degraded-bigquery-down'] AS ARRAY<STRING>),  -- in_tags
  CAST(NULL AS STRING),  -- in_superseded_by
  'D1 2026-12-14',  -- in_source_session
  'a076411eb8c7c4858687e375868f158bb44d321022e6882bd54c3311fc8872ea'  -- in_expected_sha256
);
