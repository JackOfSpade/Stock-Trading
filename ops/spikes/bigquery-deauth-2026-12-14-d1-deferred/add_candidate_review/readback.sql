SELECT entry_id, event_ts, entry_type, superseded_by, BYTE_LENGTH(body_md) AS body_bytes,
  BYTE_LENGTH(TO_JSON_STRING(fields)) AS fields_bytes
FROM `stock-trading-498512.events.decision_log`
WHERE entry_date = DATE '2026-12-14'
  AND 'sha256:a9489bf3cbec963e05233288b6a049ecb75391cdb1e2359aa4c4ebe11d5871fa' IN UNNEST(tags)
ORDER BY event_ts;
