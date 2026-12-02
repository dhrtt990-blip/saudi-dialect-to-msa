# V3-R2 final evidence audit — 3 December 2026

Scope: read-only inspection of main at `24794c84d79bf31a192c665a149acbfbe6a54612`, merged PRs #10 and #11, the published score record, the frozen benchmark digest, historical aggregate and target definitions. Main CI run 46977687203 succeeded. No model was rerun; passing CI does not certify human judgments.

## Findings

- PR #10 is merged; its calibration record is retained. PR #11 publishes `results/v3_r2_final_scores.json` and reports 206 rated outputs, both sets 198/198 and zero unresolved rows. README claims 33 settled disagreements; the aggregate shows 16 differing verdicts and 17 differing fact sets before settlement, but the overlap and exact union cannot be established from these totals.
- Golden and three prediction digests in the new aggregate match the prior aggregate. The frozen benchmark blob and historical aggregate are unchanged.
- Automatic pass counts 82/88/89 match the earlier record. Human correctness is reported as 33/44/44. Counts for all three systems reconcile with releases/withholds and the key-fact breakdowns.
- Exact sign test recomputed from 21 gains and 10 losses: 0.07075554598122835. Net gain 11; T1 remains not met. T2 is not met (40/90 problematic releases), T3 met (10 withheld, 1 needless), T4 met (32/40, 1/60).
- Checker confusion matrix: TP 9, FP 1, FN 40, TN 50; precision 90%, recall 18.37%.
- 190/206 verdict and 189/206 fact-set agreement are the revised-sheet counts. Neither is independent blind agreement; cite historical round one with methodology.

## Evidence required before full certification

The latest private sheet available to the audit is `V3_R2_judgments_calibrated_2026-12-02.csv` (SHA-256 `4c6bb70de6bd421219c143c389bed32f94c9ceeec55b0323e2ef12c5bdecdaf1`): 206 keys, 94 A re-checks, 198 B re-checks, zero final verdict or fact settlement cells. The private final sheet was not present among available attachments or retrieved Drive/email search results. Obtain:

1. Mohammed's completed 104-row workbook and approval, with its digest.
2. Post-recheck sheet and joint adjudication record with actual decisions and approval, including t096 exact output and t100 word-list decision.
3. Final 206-key judgment CSV, digest and scoring stdout/log; compare all protected text, keys and previously approved answers against the calibrated checkpoint.
4. Replay `scripts/relink_v3_r2.py` with the original saved predictions and final judgment CSV; compare the generated scores, agreement, targets and checker counts to PR #11. Keep private files outside the public repository.

The aggregate is not rejected or altered; its row-level provenance remains unverified. Do not claim independent reproduction or completed human approval from the aggregate alone. Other remaining deliverables: measured local latency, safety case confirmation, final PDF report, 5–8 minute video with one unedited local demo, marker access to the model and evidence, and upstream licensing clarification.

## Reproduce the public consistency check

Run `python scripts/check_final_score_aggregate.py` from a clean clone. The check uses only public files and explicitly does not replace replay of the private judgment sheet. Its regression tests are in `tests/test_final_score_aggregate.py`.
