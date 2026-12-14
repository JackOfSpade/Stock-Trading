SELECT entry_id, event_ts, entry_type, superseded_by, BYTE_LENGTH(body_md) AS body_bytes,
  BYTE_LENGTH(TO_JSON_STRING(fields)) AS fields_bytes
FROM `stock-trading-498512.events.decision_log`
WHERE entry_date = DATE '2026-12-14'
  AND 'sha256:b210cfba0296912606bf33aa93c0d50d6d59b180454281f094f4355a0a4c69c5' IN UNNEST(tags)
ORDER BY event_ts;
