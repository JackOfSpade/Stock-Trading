SELECT entry_id, event_ts, entry_type, superseded_by, BYTE_LENGTH(body_md) AS body_bytes,
  BYTE_LENGTH(TO_JSON_STRING(fields)) AS fields_bytes
FROM `stock-trading-498512.events.decision_log`
WHERE entry_date = DATE '2026-12-13'
  AND 'sha256:8f52cf921496188cc47d0b500ca0950531eadf63c759010425857b77b04af0fc' IN UNNEST(tags)
ORDER BY event_ts;
