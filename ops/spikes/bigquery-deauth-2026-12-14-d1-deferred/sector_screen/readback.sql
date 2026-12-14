SELECT entry_id, event_ts, entry_type, superseded_by, BYTE_LENGTH(body_md) AS body_bytes,
  BYTE_LENGTH(TO_JSON_STRING(fields)) AS fields_bytes
FROM `stock-trading-498512.events.decision_log`
WHERE entry_date = DATE '2026-12-14'
  AND 'sha256:a076411eb8c7c4858687e375868f158bb44d321022e6882bd54c3311fc8872ea' IN UNNEST(tags)
ORDER BY event_ts;
