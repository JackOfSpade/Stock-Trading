-- bigquery/282_queue_gate.sql (2026-12-12)
-- Project: stock-trading-498512. Apply after bigquery/12_cadence_monitor.sql (ops.sp_routine_start /
-- ops.sp_routine_end), bigquery/230_run_outcome_notification.sql (ops.sp_log_run) and
-- bigquery/281_connector_preflight_auto_resolve.sql (ops.sp_auto_resolve_alerts). New object only.
-- OWNER DIRECTIVE 2026-12-12 (interactive session): "Run AR_att, AR_orc and SL2 only when their queues
-- have work ... Yes, build it", for the shared weekly Claude quota.
--
-- ===== WHY =====
-- AR_att and AR_orc fire every Sun-Thu (queue_driven: the WORK is queue-gated, the FIRING is not) and
-- most fires are quiet: 60 days to 2026-12-12, AR_att 23 of 33 and AR_orc 22 of 32 completed with
-- rows_written 0. Each plan section already has a QUIET-RUN FAST PATH, but a fire reaches it only after
-- loading its plan slice (task_plan/AR_att.md 262 KB, task_plan/AR_orc.md 349 KB), which is most of a
-- quiet fire's cost. This procedure evaluates the same fast-path conjuncts in SQL, so the trigger
-- instruction can call it BEFORE reading any file and end the session on a quiet day.
--
-- ===== CONTRACT =====
-- CALL ops.sp_queue_gate(routine, session_id, branch, verbatim trigger instruction) returns ONE row
-- (decision, reason) as its LAST result:
--   'SKIP' -- every conjunct of that routine's QUIET-RUN FAST PATH holds. The procedure has ALREADY
--             written the run's paired ops.run_log rows through ops.sp_routine_start (with the
--             instruction, so state.instruction_drift keeps its sample) and ops.sp_routine_end
--             ('completed', rows 0, error NULL, a real note beginning 'QUEUE-GATE SKIP'). Every monitor
--             of the queue_driven class keeps its evidence: queue_driven_missed_fire (bigquery/241) and
--             queue_driven_silent (bigquery/132) read the completed row, stalled_runs and
--             run_log_unpaired_terminal see a paired start, run_log_note_missing sees a real note, and
--             AR_orc's sp_assert_deps('AR_orc', ['AR_att'], today) is satisfied by AR_att's row.
--   'RUN'  -- anything else, and the reason says which conjunct failed. Nothing is written; the session
--             performs the routine in full from its plan, exactly as before this file.
-- FAIL-OPEN: any error inside the gate returns 'RUN'. The worst case of a gate defect is today's cost,
-- never a skipped duty -- EXCEPT a predicate that is too narrow, which skips real work silently. Hence
-- the WEEKLY BACKSTOP: 'RUN' whenever the routine has no completed full (non-gate) run in the last 6
-- Denver days, so a missed conjunct is exercised at least weekly by the full fast path.
--
-- ===== THE CONJUNCTS, mirrored from Claude_Task_Plan.md (KEEP IN LOCKSTEP) =====
-- AR_att, "Adversarial Review Attacker — regular routine" QUIET-RUN FAST PATH steps (5)-(7): the STEP 0
--   stranded-transcript query, the due scan + RESIDUAL SWEEP query, and the open
--   review_queue_undrainable_status count, each verbatim with <today> = state.trading_day_today.today.
-- AR_orc, "Adversarial Review Orchestrator — regular routine" QUIET-RUN FAST PATH steps (3) and (6)-(10):
--   AR_att completed today (the DEPENDENCY GATE; when it would raise, the full path must raise it);
--   STEP 0's detect join; STEP 0.5's query; the due scan; the RESIDUAL SWEEP count plus any open
--   review_orchestrator_due_date_unparseable (its heal is an action); and the NOTICE-CLOSE PASS, as
--   existence tests of its two UPDATEs (any open prose_regression_confirmed; any open
--   router_amendment_action_required with a higher-cycle PENDING_REVIEW row).
-- A change to either fast path's conjuncts MUST change this procedure in the same commit, or the gate
-- skips work the plan now requires. Both plan sections carry a QUEUE GATE paragraph saying so.
--
-- ===== NOT GATED, AND WHY =====
-- SL2: its session also hosts SL3 (RUNBOOK §58), whose every fire writes an arsenal-heartbeat and a
-- judgment-bearing re-resolve row and whose absence raises a missed_run CRITICAL (SL3 is daily_sun_thu,
-- catchup_safe). SL2 cannot end its session on a quiet day, and gating only its own short section saves
-- little. Not gated; see RUNBOOK §59.
-- Skipped on a gated fire, deliberately: AR_orc's Calendar probe (OPS1 probes all four connectors every
-- Sun-Thu morning) and the CATCH-UP EVIDENCE WINDOW read (no CATCHUP token is owed by a
-- catchup_safe=false routine that fired on schedule). sp_auto_resolve_alerts is still called.

CREATE OR REPLACE PROCEDURE `stock-trading-498512.ops.sp_queue_gate`(
  in_routine STRING, in_session STRING, in_branch STRING, in_instruction STRING
)
BEGIN
  DECLARE today DATE;
  DECLARE last_full DATE;
  DECLARE basis DATE;
  DECLARE reasons ARRAY<STRING> DEFAULT [];
  DECLARE n_step0, n_due, n_heal, n_step05, n_sweep, n_notice INT64 DEFAULT 0;
  DECLARE gate_note STRING;

  IF in_routine IS NULL OR in_routine NOT IN ('AR_att', 'AR_orc') THEN
    SELECT 'RUN' AS decision, CONCAT('routine ', COALESCE(in_routine, 'NULL'), ' is not gated') AS reason;
    RETURN;
  END IF;
  IF in_instruction IS NULL OR TRIM(in_instruction) = '' THEN
    SELECT 'RUN' AS decision, 'no instruction passed -- the start row needs it' AS reason;
    RETURN;
  END IF;

  SET today = (SELECT ANY_VALUE(today) FROM `stock-trading-498512.state.trading_day_today`);
  IF today IS NULL THEN
    SELECT 'RUN' AS decision, 'state.trading_day_today returned no date' AS reason;
    RETURN;
  END IF;

  -- The fast path's best-effort resolver call, kept so a gated fire does not lose it.
  BEGIN
    CALL `stock-trading-498512.ops.sp_auto_resolve_alerts`();
  EXCEPTION WHEN ERROR THEN SELECT @@error.message;
  END;

  -- WEEKLY BACKSTOP: the last completed run that was NOT a gate skip.
  SET last_full = (
    SELECT MAX(run_date) FROM `stock-trading-498512.ops.run_log`
    WHERE routine = in_routine AND status = 'completed'
      AND NOT STARTS_WITH(COALESCE(note, ''), 'QUEUE-GATE SKIP')
  );
  IF last_full IS NULL OR last_full < DATE_SUB(today, INTERVAL 6 DAY) THEN
    SET reasons = ARRAY_CONCAT(reasons, [CONCAT('weekly full-run backstop due (last full run ',
      COALESCE(CAST(last_full AS STRING), 'never'), ')')]);
  END IF;

  IF in_routine = 'AR_att' THEN
    -- (5) STEP 0 stranded-transcript reconciliation, verbatim.
    SET n_step0 = (
      SELECT COUNT(*)
      FROM `stock-trading-498512.state.open_queue_detail` q
      JOIN `stock-trading-498512.state.adversarial_reviews_current` r
        ON r.queue_event_id = q.event_id AND r.role = 'attacker'
      WHERE q.queue = 'PENDING_REVIEW' AND q.status = 'pending'
    );
    -- (6) due scan + RESIDUAL SWEEP, verbatim.
    SET n_due = (
      SELECT COUNT(*) FROM `stock-trading-498512.state.open_queue_detail`
      WHERE queue = 'PENDING_REVIEW'
        AND (status NOT IN ('pending', 'attacker-complete')
             OR (status = 'pending'
                 AND (due_date IS NULL
                      OR SAFE.PARSE_DATE('%Y-%m-%d', JSON_VALUE(payload, '$.attacker_due_date')) IS NULL
                      OR SAFE.PARSE_DATE('%Y-%m-%d', JSON_VALUE(payload, '$.attacker_due_date')) <= today)))
    );
    -- (7) the sweep's heal check, verbatim.
    SET n_heal = (
      SELECT COUNT(*) FROM `stock-trading-498512.ops.alerts`
      WHERE category = 'review_queue_undrainable_status' AND NOT resolved
    );
    IF n_step0 > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('STEP 0 stranded rows ', CAST(n_step0 AS STRING))]); END IF;
    IF n_due > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('due or residual-sweep rows ', CAST(n_due AS STRING))]); END IF;
    IF n_heal > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('open review_queue_undrainable_status ', CAST(n_heal AS STRING))]); END IF;
    SET basis = (
      SELECT DATE(MAX(first_ts), 'America/Denver') FROM (
        SELECT item_key, MIN(event_ts) AS first_ts FROM `stock-trading-498512.events.queue_events`
        WHERE queue = 'PENDING_REVIEW' GROUP BY item_key)
    );
    SET gate_note = CONCAT(
      'QUEUE-GATE SKIP (ops.sp_queue_gate, bigquery/282): AR_att quiet on ', CAST(today AS STRING),
      ' -- STEP 0 clean (0 stranded), no due entry, RESIDUAL SWEEP clean (0), open review_queue_undrainable_status 0. ',
      'Last PENDING_REVIEW enqueue ', COALESCE(CAST(basis AS STRING), 'none'),
      ' (gap ', COALESCE(CAST(DATE_DIFF(today, basis, DAY) AS STRING), 'n/a'), 'd); last full run ',
      CAST(last_full AS STRING), '. Plan not read, no sub-agent, no repo access. REPO OUTPUT: NONE');
  ELSE
    -- (3) DEPENDENCY GATE: when it would raise, the full path must be the one to raise it.
    IF NOT EXISTS (
      SELECT 1 FROM `stock-trading-498512.ops.run_log`
      WHERE routine = 'AR_att' AND run_date = today AND status = 'completed'
    ) THEN
      SET reasons = ARRAY_CONCAT(reasons, ['AR_att has no completed run today (dependency gate)']);
    END IF;
    -- (6) STEP 0 detect: an attacker-complete row whose cycle already carries an orchestrator transcript.
    SET n_step0 = (
      SELECT COUNT(*)
      FROM `stock-trading-498512.state.open_queue_detail` q
      JOIN `stock-trading-498512.state.adversarial_reviews_current` a
        ON a.review_id = q.item_key
       AND a.cycle_number = SAFE_CAST(JSON_VALUE(q.payload, '$.cycle_number') AS INT64)
       AND a.role = 'orchestrator'
      WHERE q.queue = 'PENDING_REVIEW' AND LOWER(q.status) = 'attacker-complete'
    );
    -- (7) STEP 0.5, verbatim.
    SET n_step05 = (
      WITH latest AS (
        SELECT * FROM `stock-trading-498512.events.queue_events` WHERE queue = 'PENDING_REVIEW'
        QUALIFY ROW_NUMBER() OVER (PARTITION BY queue, item_key ORDER BY event_ts DESC) = 1)
      SELECT COUNT(*) FROM latest
      WHERE UPPER(status) = 'COMPLETE'
        AND (REGEXP_CONTAINS(COALESCE(note, ''), r'echo_suspect_cap_reached')
             OR REGEXP_CONTAINS(COALESCE(JSON_VALUE(payload, '$.outcome'), ''), r'echo_suspect_cap_reached'))
        AND event_ts <= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 3 DAY)
    );
    -- (8) due scan, verbatim.
    SET n_due = (
      SELECT COUNT(*) FROM `stock-trading-498512.state.open_queue_detail` q
      WHERE q.queue = 'PENDING_REVIEW' AND LOWER(q.status) = 'attacker-complete'
        AND SAFE.PARSE_DATE('%Y-%m-%d', JSON_VALUE(q.payload, '$.orchestrator_due_date')) <= today
        AND NOT EXISTS (
          SELECT 1 FROM `stock-trading-498512.state.adversarial_reviews_current` a
          WHERE a.review_id = q.item_key
            AND a.cycle_number = SAFE_CAST(JSON_VALUE(q.payload, '$.cycle_number') AS INT64)
            AND a.role = 'orchestrator')
    );
    -- (9) RESIDUAL SWEEP count off the raw table, latest row per item_key, plus its heal (an action).
    SET n_sweep = (
      WITH latest AS (
        SELECT * FROM `stock-trading-498512.events.queue_events` WHERE queue = 'PENDING_REVIEW'
        QUALIFY ROW_NUMBER() OVER (PARTITION BY item_key ORDER BY event_ts DESC) = 1)
      SELECT COUNT(*) FROM latest
      WHERE LOWER(status) = 'attacker-complete'
        AND SAFE.PARSE_DATE('%Y-%m-%d', JSON_VALUE(payload, '$.orchestrator_due_date')) IS NULL
    ) + (
      SELECT COUNT(*) FROM `stock-trading-498512.ops.alerts`
      WHERE category = 'review_orchestrator_due_date_unparseable' AND NOT resolved
    );
    -- (10) NOTICE-CLOSE PASS: would either UPDATE resolve a row?
    SET n_notice = (
      SELECT COUNT(*) FROM `stock-trading-498512.ops.alerts`
      WHERE category = 'prose_regression_confirmed' AND NOT resolved
    ) + (
      SELECT COUNT(*) FROM `stock-trading-498512.ops.alerts` a
      WHERE a.category = 'router_amendment_action_required' AND NOT a.resolved
        AND EXISTS (
          SELECT 1 FROM `stock-trading-498512.events.queue_events` q
          WHERE q.queue = 'PENDING_REVIEW' AND q.item_key = JSON_VALUE(a.payload, '$.review_id')
            AND SAFE_CAST(JSON_VALUE(q.payload, '$.cycle_number') AS INT64)
                > SAFE_CAST(JSON_VALUE(a.payload, '$.cycle_number') AS INT64))
    );
    IF n_step0 > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('STEP 0 stranded verdicts ', CAST(n_step0 AS STRING))]); END IF;
    IF n_step05 > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('STEP 0.5 cool-off rows ', CAST(n_step05 AS STRING))]); END IF;
    IF n_due > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('due entries ', CAST(n_due AS STRING))]); END IF;
    IF n_sweep > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('residual sweep or open heal ', CAST(n_sweep AS STRING))]); END IF;
    IF n_notice > 0 THEN SET reasons = ARRAY_CONCAT(reasons, [CONCAT('notice-close pass would resolve ', CAST(n_notice AS STRING))]); END IF;
    SET basis = (
      SELECT DATE(MAX(event_ts), 'America/Denver') FROM `stock-trading-498512.events.queue_events`
      WHERE queue = 'PENDING_REVIEW' AND LOWER(status) = 'attacker-complete'
    );
    SET gate_note = CONCAT(
      'QUEUE-GATE SKIP (ops.sp_queue_gate, bigquery/282): AR_orc quiet on ', CAST(today AS STRING),
      ' -- all five conjuncts hold: STEP 0 reconciled nothing, STEP 0.5 no row, due scan no row, RESIDUAL SWEEP 0 with nothing to heal, NOTICE-CLOSE PASS nothing to resolve. ',
      'Last attacker-complete handoff ', COALESCE(CAST(basis AS STRING), 'none'),
      ' (gap ', COALESCE(CAST(DATE_DIFF(today, basis, DAY) AS STRING), 'n/a'), 'd); last full run ',
      CAST(last_full AS STRING), '. Plan not read, no sub-agent, no repo access. REPO OUTPUT: NONE');
  END IF;

  IF ARRAY_LENGTH(reasons) > 0 THEN
    SELECT 'RUN' AS decision, ARRAY_TO_STRING(reasons, '; ') AS reason;
    RETURN;
  END IF;

  -- Quiet: write the paired rows back to back, then report.
  CALL `stock-trading-498512.ops.sp_routine_start`(in_routine, today, in_session, in_branch, in_instruction);
  CALL `stock-trading-498512.ops.sp_routine_end`(in_routine, today, 'completed', in_session, in_branch, 0, NULL, gate_note);
  SELECT 'SKIP' AS decision, gate_note AS reason;
EXCEPTION WHEN ERROR THEN
  SELECT 'RUN' AS decision, CONCAT('gate error, run in full: ', @@error.message) AS reason;
END;

-- VERIFICATION (read-only). NOTE: double-dash line comments only; a trailing C-style block comment after
-- the last statement causes permanent live-sql-parity drift.
-- 1. The procedure exists:
--    SELECT routine_name FROM `stock-trading-498512.ops.INFORMATION_SCHEMA.ROUTINES` WHERE routine_name = 'sp_queue_gate';
-- 2. Gate rows written so far:
--    SELECT routine, run_date, SUBSTR(note, 1, 80) FROM `stock-trading-498512.ops.run_log`
--    WHERE STARTS_WITH(note, 'QUEUE-GATE SKIP') ORDER BY log_ts DESC;
