CALL `stock-trading-498512.ops.sp_log_decision_checked`(
  DATE '2026-12-13',  -- in_entry_date
  'research-screen',  -- in_entry_type
  CAST(NULL AS STRING),  -- in_strategy
  CAST(NULL AS STRING),  -- in_ticker
  CAST(NULL AS STRING),  -- in_decision
  CAST(NULL AS STRING),  -- in_conviction
  CAST(NULL AS NUMERIC),  -- in_conviction_pct
  CAST(NULL AS STRING),  -- in_sub_pattern
  CAST(NULL AS STRING),  -- in_theater_check
  'D1 sector-move screen 2026-12-13 (session 2026-12-11, degraded): XLE, XLU surfaced',  -- in_title
  'Sector-move screen for session 2026-12-11, D1 2026-12-13 in DEGRADED MODE (row landed late from ops/spikes/bigquery-deauth-2026-12-13-d1-deferred-writes.md). XLE -4.81% on the Brent drop and XLU -2.50% on the AI-power leg passed; XLC +1.32% and XLK +1.21% were index-weight rebounds. Seven other sectors moved less than 1%.',  -- in_body_md
  '{"routine":"D1","screen":"sector-move","target_session":"2026-12-11","population_rail":"any GICS sector ETF close-to-close move >=1% (11 SPDR sector ETFs, IBKR regular-session daily bars) or notable intraday dispersion","legacy_rule":"sector ETF move >=2% (old record-only bar)","selection_rule":"All 11 SPDR sector ETFs measured on IBKR ONE_DAY regular-session bars (outside_rth=false) at the regist'
  'ry contract ids; every 12-10 close matched the 2026-12-10 Daily.md; Layer-2 judgment on the 4 that cleared the 1% rail; drivers from the developments leg and the single-name event leg.","rail_tally":4,"universe_measured":11,"surfaced_count":2,"agreement":{"both":2,"ai_only":0,"rule_only":0},"passed":[{"name":"XLE","metric_pct":-4.8066,"prior_close":61.79,"event_close":58.82,"conviction_pct":60,"re'
  'ason":"Energy -4.81% as Brent fell 6.0% to 84.77 (BZUSD, provisional same-evening read, 84.77 on 2026-12-11 vs 90.18 on 2026-12-10) and WTI 5.75% on de-escalation hope, CTA selling and a 2027 surplus view, with no Iran ceasefire, settlement or Hormuz reopening in force; producers and services fell 5-10%.","below_spec_floor":false,"legacy_rule_pass":true,"contract_id":4215217},{"name":"XLU","metric'
  '_pct":-2.4953,"prior_close":42.88,"event_close":41.81,"conviction_pct":45,"reason":"Utilities -2.50% on a day the 10-year fell about 4bp, so not a rates move: the AI-power and data-center demand leg sold off again after the Nscale financing pause, while the broad tape rose. Driver attribution is moderate.","below_spec_floor":false,"legacy_rule_pass":true,"contract_id":4215235}],"rejected_notable":'
  '[{"name":"XLC","metric_pct":1.3238,"prior_close":109.53,"event_close":110.98,"conviction_pct":30,"reason":"Communication services +1.32%, led by META +5.85% (JPMorgan top pick, AI rebound); index-weight driven, no sector event.","below_spec_floor":false,"legacy_rule_pass":false,"contract_id":322317077},{"name":"XLK","metric_pct":1.2127,"prior_close":154.2,"event_close":156.07,"conviction_pct":30,"'
  'reason":"Technology +1.21% on a semis rebound (SOX about +4%, AVGO +8.7%, MU +6.6%) after the 12-10 rout; a partial retrace, not a new sector event.","below_spec_floor":false,"legacy_rule_pass":false,"contract_id":4215230}],"below_rail":{"XLF":-0.6585,"XLV":-0.1002,"XLY":0.7957,"XLP":-0.7007,"XLI":0.6586,"XLB":0.2211,"XLRE":0.4611},"run_mode":"DEGRADED (BigQuery de-authed 2026-12-13)"}',  -- in_fields
  CAST([] AS ARRAY<STRING>),  -- in_refs
  CAST(['D1', 'research-screen', 'degraded-bigquery-down'] AS ARRAY<STRING>),  -- in_tags
  CAST(NULL AS STRING),  -- in_superseded_by
  'D1 2026-12-13',  -- in_source_session
  '60d840d1a936606c117e259bb40b080ae8fe8bbc018d4629e5a341bb986a5b92'  -- in_expected_sha256
);
