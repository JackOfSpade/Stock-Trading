-- 284: ops.sp_score_theater re-scores a row whose stored reason is degenerate.
-- Carries bigquery/143 section (4) forward with ONE added predicate in the "already scored" guard.
-- Alert 0844c6f0 (2026-12-10): review div-D-202612-1 was stored with judge_reason 'Wait', so the
-- judge_independent verdict beside it had no auditable rationale, and the guard never re-scored it.
-- A reason under 20 characters now counts as unscored (the shortest sound reason on record is 259).
-- Apply live after merge, then CALL `stock-trading-498512.ops.sp_score_theater`();

CREATE OR REPLACE PROCEDURE `stock-trading-498512.ops.sp_score_theater`()
BEGIN
  MERGE `stock-trading-498512.analytics.theater_judge` T
  USING (
    SELECT g.review_id, g.strategy, g.review_type, g.review_date, g.cycle_number, g.self_certified,
           g.independent AS judge_independent, g.reason AS judge_reason,
           -- self-cert "claims independence" = DIVERGENT or MIXED (partial independence); CONVERGENT = theater.
           -- So agree when that claim matches the judge: (DIVERGENT|MIXED) = independent. (MIXED must count
           -- as independence-consistent, else a MIXED review the judge finds independent is mis-scored as a
           -- disagreement.)
           ((UPPER(g.self_certified) LIKE '%DIVERGENT%' OR UPPER(g.self_certified) LIKE '%MIXED%') = g.independent) AS agrees_with_self_cert
    FROM AI.GENERATE_TABLE(
      MODEL `stock-trading-498512.ops.gemini`,
      (
        SELECT p.review_id, p.strategy, p.review_type, p.review_date, p.cycle_number,
               p.self_certified,
               CONCAT(
                 'Two adversarial reviewers examined the same artifact. The ATTACKER argues the bear/defect case; ',
                 'the ORCHESTRATOR independently adjudicates. Question: did the ORCHESTRATOR surface INDEPENDENT ',
                 'disagreement — substantive points the attacker did NOT make, or a verdict reached via reasoning ',
                 'that diverges from the attacker — rather than merely restating/agreeing with the attacker (which ',
                 'would be "theater")? Return independent=TRUE only for genuine independent reasoning.\n\n',
                 '=== ATTACKER (verdict: ', COALESCE(p.att_verdict,''), ') ===\n', SUBSTR(COALESCE(p.att_body,''), 1, 4000),
                 '\n\n=== ORCHESTRATOR (verdict: ', COALESCE(p.orc_verdict,''), ') ===\n', SUBSTR(COALESCE(p.orc_body,''), 1, 4000)
               ) AS prompt
        FROM (
          SELECT a.review_id, o.strategy, o.review_type, o.review_date, a.cycle_number,
                 o.theater_check AS self_certified,
                 a.verdict AS att_verdict, a.body_md AS att_body,
                 o.verdict AS orc_verdict, o.body_md AS orc_body
          FROM (
            SELECT review_id, cycle_number, verdict, body_md
            FROM `stock-trading-498512.state.adversarial_reviews_current`
            WHERE role = 'attacker'
            QUALIFY ROW_NUMBER() OVER (PARTITION BY review_id, cycle_number ORDER BY event_ts DESC) = 1
          ) a
          JOIN (
            SELECT review_id, cycle_number, strategy, review_type, review_date, theater_check, verdict, body_md
            FROM `stock-trading-498512.state.adversarial_reviews_current`
            WHERE role = 'orchestrator'
            QUALIFY ROW_NUMBER() OVER (PARTITION BY review_id, cycle_number ORDER BY event_ts DESC) = 1
          ) o
            ON a.review_id = o.review_id AND a.cycle_number = o.cycle_number
          -- Exactly ONE row per review_id: the newest cycle for which BOTH roles exist.
          QUALIFY ROW_NUMBER() OVER (PARTITION BY a.review_id ORDER BY a.cycle_number DESC) = 1
        ) p
        -- Score when never scored, OR when the paired cycle is newer than what was scored. A
        -- pre-cycle_number row reads NULL -> -1, so it re-scores exactly once.
        WHERE NOT EXISTS (
          SELECT 1 FROM `stock-trading-498512.analytics.theater_judge` tj
          WHERE tj.review_id = p.review_id
            AND COALESCE(tj.cycle_number, -1) >= p.cycle_number
            AND LENGTH(TRIM(COALESCE(tj.judge_reason, ''))) >= 20)
      ),
      STRUCT('independent BOOL, reason STRING' AS output_schema, 0.0 AS temperature)
    ) g
  ) S
  ON T.review_id = S.review_id
  WHEN MATCHED THEN UPDATE SET
    strategy = S.strategy, review_type = S.review_type, review_date = S.review_date,
    cycle_number = S.cycle_number, self_certified = S.self_certified,
    judge_independent = S.judge_independent, judge_reason = S.judge_reason,
    agrees_with_self_cert = S.agrees_with_self_cert, scored_ts = CURRENT_TIMESTAMP()
  WHEN NOT MATCHED THEN INSERT
    (review_id, strategy, review_type, review_date, cycle_number, self_certified, judge_independent, judge_reason, agrees_with_self_cert)
    VALUES (S.review_id, S.strategy, S.review_type, S.review_date, S.cycle_number, S.self_certified, S.judge_independent, S.judge_reason, S.agrees_with_self_cert);
END;
