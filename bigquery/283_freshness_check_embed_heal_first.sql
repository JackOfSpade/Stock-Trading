-- 283_freshness_check_embed_heal_first.sql (2026-12-16)
-- Project: stock-trading-498512. Apply after 282_queue_gate.sql.
--
-- SUPERSEDES bigquery/173_freshness_cadence_aware.sql section 4 (ops.sp_sq_daily_freshness_check).
-- SQ_VERSION v4 -> v5. PAIRED with the bigquery/63 registry bump -- apply this procedure first.
--
-- WHY. On 2026-12-16 the 05:00 UTC check raised a CRITICAL 'staleness' with every component green
-- except embeddings_healthy. A catch-up run had inserted a decision_log row at 04:44 without
-- embedding it, and the scheduled embed heal (ops.sp_sq_embed_pending) does not run until 07:20.
-- The check therefore paged on a backlog that was due to clear by itself. It now runs the same
-- idempotent heal first; the RAISE predicate, category, severity and payload are unchanged.

CREATE OR REPLACE PROCEDURE `stock-trading-498512.ops.sp_sq_daily_freshness_check`()
BEGIN
  CALL `stock-trading-498512.ops.sp_beat_heartbeat`('sq:daily_freshness_check', 'v5', 'daily_freshness_check.sql ran');
  -- v5 (bigquery/283): heal the embedding backlog BEFORE reading embeddings_healthy. A failure here
  -- is swallowed, so the check below still runs and still raises on a genuinely unhealthy pipeline.
  BEGIN
    CALL `stock-trading-498512.ops.sp_embed_pending`();
  EXCEPTION WHEN ERROR THEN
    SELECT @@error.message;
  END;
  BEGIN
    -- STALENESS PART-3 (MON, 2026-07-17 source-echo suppression) narrowed this dead-man to the genuine
    -- DATA-STALENESS COMPONENTS only -- dropping state.system_health.all_green's open_critical_alerts
    -- term, which had made this an alert-on-alert ECHO: any open critical flipped all_green FALSE and
    -- re-raised a content-free 'staleness' critical here, and a staleness echo of a since-healed
    -- overnight transient then kept trading disabled all day while D2a hit a FATAL gate whose clear
    -- condition needed the very marks D2a would ingest (the 2026-07-14/07-17 circular deadlock;
    -- bigquery/78 broke it at the GATE layer, this stopped it at the SOURCE).
    --
    -- v4 (2026-08-15, bigquery/173) keeps that shape and only changes the two freshness components
    -- from marks_fresh/engine_fresh to marks_current/engine_current -- i.e. from "covers the last
    -- MARKET trading day" to "covers every trading day a SCHEDULED D2a run has already had the chance
    -- to ingest". Under the Sun-Thu daily tier the old form was structurally unsatisfiable from Friday
    -- 22:40 UTC until Sunday's D2a, so this fired -- and failed this DTS job -- twice every weekend
    -- with nothing wrong. See bigquery/173's header for the full derivation and for why the fix is
    -- schedule-derived rather than keyed on D2a having actually run (that would make the dead-man's
    -- switch vacuous precisely when D2a has stopped). embeddings_healthy and position_drift_detected
    -- are unchanged; neither is cadence-coupled.
    IF (SELECT NOT (marks_current AND engine_current AND embeddings_healthy AND NOT position_drift_detected)
        FROM `stock-trading-498512.state.system_health`) THEN
      CALL `stock-trading-498512.ops.sp_raise_alert_once`(
        'critical', 'scheduled.freshness', 'staleness',
        'Daily freshness check: a data-staleness component (marks/engine freshness, embedding health, or position reconciliation) is not green',
        (SELECT TO_JSON_STRING(t) FROM `stock-trading-498512.state.system_health` t));
      RAISE USING MESSAGE = CONCAT(
        'STOCK-TRADING freshness check FAILED (data-staleness component not green): ',
        (SELECT TO_JSON_STRING(t) FROM `stock-trading-498512.state.system_health` t));
    END IF;
  END;
END;
