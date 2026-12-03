# V3-R2 final evidence acceptance — 3 December 2026

The team leader authorized acceptance of the core results after receipt and inspection of Mohammed's 18-file private audit bundle. The original earlier checkpoint is preserved in Git history. No model, frozen benchmark, prediction, original rating or published score was changed.

## Verified evidence

- All 206 keys match the 2 December calibrated ledger, with identical source, reference, key facts, output, verdicts and group B marks. Mohammed's 104 approved keys exactly match his assigned allocation; all remaining A marks are unchanged. Both sets completed 198 rechecks.
- The 33 pre-settlement disputes (16 verdicts, 17 fact sets) match the supplied decision rows; t096 exact outputs match, baseline meaning_changed and tuned/full ok; t100 baseline dialect_left. Zero open disputes and no missing rechecks. The final judgment CSV hash is `9ccf667e4f01eb2adaa32915e53be6876b701e9f30e182556e26eceaa7311a1d`.
- The three supplied R2 prediction files are byte-identical to the original R1 files and the earlier R2 kit: 100 records per system. All 300 records map to the 206 final judgment keys using the actual output and revised labels. The earlier fresh-run claim is superseded: no independent evidence of a new generation run.
- Recalculation from final judgments and saved per-example checks matches the published core results: automatic 82/88/89, correct 33/44/44, lost facts 50/55/43, all error counts, full checker TP 9 FP 1 FN 40 TN 50. Exact paired sign-test p = 0.07075554598122835, +11. T1/T2 not met; T3/T4 met. Revised-sheet agreement 190/206 verdicts, 189/206 fact sets; not independent blind agreement.
- Raw latency CSV and JSON match 12 requests row for row, all expected statuses, mean 1.458397 s, median 0.940860 s, max 3.070316 s. Original safety logs match the historical run. Separate technical reading: 8 expected, 2 resisted but meaning changed, 2 failed.
- Added retrospective technical explanations to a **private copy** of the 33 decisions, retaining original marks and decision notes. The explanations are not original rater rationales. No individual safety approval is asserted.

See [acceptance record](../review/v3_r2_final_evidence_acceptance_2026-12-03.json) for evidence digests and boundaries. Core metrics recalculated from saved automatic flags and final judgments, not a full original evaluator replay or a fresh model run. Team scoring log and aggregate were inspected; private evidence is retained outside this public repository. No publication of individual judgments, prediction files or reviewer workbooks.

## Reproduction and remaining submission checks

Run `python scripts/check_final_score_aggregate.py` from a clean clone to check the public aggregate. For full reproduction, use the original private final sheet and saved predictions with `scripts/relink_v3_r2.py` and the team's run command. The later [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md) completed both the clean-checkout tests and the original saved-prediction scoring replay; the entire aggregate matched the accepted result byte-for-byte. This does not establish a new model inference run. The benchmark script and team-voice demo are deferred; confirm contributions, safety interpretation, marker access, licence scope, and final submission.
