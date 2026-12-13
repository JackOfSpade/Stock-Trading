SELECT entry_id, event_ts, entry_type, superseded_by, BYTE_LENGTH(body_md) AS body_bytes,
  BYTE_LENGTH(TO_JSON_STRING(fields)) AS fields_bytes
FROM `stock-trading-498512.events.decision_log`
WHERE entry_date = DATE '2026-12-13'
  AND 'sha256:60d840d1a936606c117e259bb40b080ae8fe8bbc018d4629e5a341bb986a5b92' IN UNNEST(tags)
ORDER BY event_ts;
