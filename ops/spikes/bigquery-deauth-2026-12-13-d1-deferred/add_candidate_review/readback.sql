SELECT entry_id, event_ts, entry_type, superseded_by, BYTE_LENGTH(body_md) AS body_bytes,
  BYTE_LENGTH(TO_JSON_STRING(fields)) AS fields_bytes
FROM `stock-trading-498512.events.decision_log`
WHERE entry_date = DATE '2026-12-13'
  AND 'sha256:df3088088ddfacea7e8179f97de3ae18895ac2faf01336b1b75bb1c630ba1ece' IN UNNEST(tags)
ORDER BY event_ts;
