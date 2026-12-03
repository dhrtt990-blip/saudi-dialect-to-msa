# V3-R2 reproducibility audit — 3 December 2026

**Status:** PASS for clean public checkout and full evaluation replay using saved predictions and adjudicated judgments.

## Tested revision and environment

- Merged main: `8f99ae13cccd33044aa94c60dd17797748a5f5ab` (PR #12).
- [Post-merge CI](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47128657549): success, 297 passed, 1 skipped.
- [Isolated frozen-source audit](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47130417316): success, exact commit checked out with full history and clean working tree; Python 3.13.18 and runtime requirements installed; 297 passed, 1 skipped. The skipped test requires private per-example files absent from the public checkout. The original scoring path was subsequently replayed with private evidence offline.
- Direct local Git clone was blocked by DNS. The isolated workflow exported only tracked public source and the historical R1 benchmark. Downloaded artifact SHA-256 matched the workflow record; the contained archive was also checked. Local Python 3.13.5 ran the unmodified evaluator from this verified archive. The audit-only PR #13 is not intended for merge.
- Golden validation: 100 rows, 335 fact labels, 40 missing-detail rows, zero errors, two existing warnings: 46 sources lack a listed dialect marker; t003 and t004 have no labelled key facts. No frozen data edits.

## Original evaluator replay

First, comparison mode independently verified 100/100 identical R1/R2 prediction records per system. In a separate invocation, the original `scripts/relink_v3_r2.py` scored the original saved predictions with the final private judgment sheet and historical metrics. Outputs were written outside the public source. All three systems' automatic scores and rows, missing-detail check and guessing table matched the historical scoring without ratings. All 206 judgment keys, 198 rechecks per set, zero open rows and final metrics were reproduced.

| System | Correct / 100 | Automatic pass / 100 | Lost labelled facts |
|---|---:|---:|---:|
| Baseline | 33 | 82 | 50 |
| Fine-tuned | 44 | 88 | 55 |
| Full pipeline | 44 | 89 | 43 |

T1/T2 not met; T3/T4 met. Exact p = 0.07075554598122835. Checker TP 9, FP 1, FN 40, TN 50.

The regenerated aggregate, accepted GitHub file and Mohammed's supplied aggregate were **byte-for-byte identical** (SHA-256 `ef238e553ddf0d2ce900a537dd15e2ac4b284ff714b684a787a8f6117cfc0929`). See the [machine-readable audit](../review/v3_r2_reproducibility_audit_2026-12-03.json). No score file, judgment or prediction was changed.

## How to reproduce

Use a full-history clone, check out the exact audited revision, and install `requirements.txt`. Run:

```bash
python -m pytest -q -rs
python -m src.validate_golden data/golden_v3_r2.jsonl
python scripts/check_final_score_aggregate.py
```

The private prediction files, run metadata, historical metrics and final judgment CSV must be provided through the team's controlled-access evidence package, outside the checkout. With these supplied:

```bash
python scripts/relink_v3_r2.py \
  --predictions /path/to/private/r1 \
  --r1-metrics /path/to/private/r1/metrics.json \
  --r2-judgments /path/to/private/V3_R2_judgments_adjudicated.csv \
  --out /path/to/private/replay \
  --public-root /path/to/replay_aggregate
cmp results/v3_r2_final_scores.json /path/to/replay_aggregate/results/public_v3_r2_summary.json
```

For a verified source archive without Git history, supply `--r1-golden /path/to/verified/golden_v3_r1_candidate.jsonl` explicitly. The `--compare` mode exits before scoring and must be invoked separately.

## Boundaries

The mock evaluation CLI (100 rows) and mock safety CLI (12 inputs) completed successfully. Their outputs are dry runs, not model performance. The actual local Streamlit/Ollama live demo, new inference, retraining, fresh independent human review, new latency or safety measurement were not performed. The public aggregate check passed as a separate test; the full original scoring replay additionally used the private final judgments. No private records, per-example outputs or model weights are published. Marker access, corpus licence scope, contribution/safety interpretation confirmations, benchmark script integration, team-voice video and final submission remain separate tasks.
