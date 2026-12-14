# Project history

This file keeps the earlier README text (up to 6 December 2026): the golden-test versions, calibration, audits and release checkpoints. The current overview is in the [README](../README.md).

---

# Saudi Dialect to Modern Standard Arabic (MSA) Rewriter

## Current delivery preparation — updated 6 December 2026

The approved submission report is C07-Rev5 Clarified (page 2 clarification approved 5 December 2026), and the approved recording deck is Rev6. Previous report files and their receipts are preserved as historical versions. Their exact SHA-256 digests, current preparation package and delivery gates are in the [current delivery manifest](../SUBMISSION_MANIFEST_V3_R2_CURRENT.json). The earlier [RC3 manifest](../SUBMISSION_MANIFEST_V3_R2.json) remains a historical snapshot. The evaluated adapter is [travel-v3-r1](https://huggingface.co/saudi-dialect/d2m-qwen3-1.7b-lora/tree/main/travel-v3-r1), not the historical root adapter. The final group video, recipient-specific marker access, and Blackboard submission are not yet verified. The delivery documentation was merged at `23ef666`; its post-merge [CI run](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47514102230) succeeded. See the [current recording guide](FINAL_GROUP_RECORDING_GUIDE.md).

| CI checkpoint | Exact commit | Test result |
|---|---|---|
| [Reproduction audit](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47128657549) | `8f99ae13cccd33044aa94c60dd17797748a5f5ab` | 297 passed, 1 skipped |
| [PR16 post-merge](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47139219112) | `31df1f11ded7ef1a605a7490ceca35440adb9320` | 301 passed, 1 skipped |
| [Frozen technical main](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47342716151) | `854a52e8b4f192fa8e40a6a7090e31599cefc054` | 316 passed, 1 skipped; separate Golden validation passed |
| [PR25 documentation checkpoint](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47454426417) | `22218a1d308f425a651c2f89c55141cef55ff10d` | success on that head only; historical pre-merge check |

The private-evidence skip is intentional in the public checkout; complete saved-output evaluation requires the controlled evidence bundle. Authorized markers can request read-only access through the team leader in coordination with the instructor. This is not evidence of granted recipient access.

[Full illustrative JSONL training-format example](TRAINING_FORMAT_EXAMPLE.md): exact training-time prompt and schema. On 6 December the example was found once in the hash-verified original training split. The approved PDF records the earlier status before that verification. The 33/41/41 historical carried-over ratings were provisional, not an independent final R1 evaluation; 33/44/44 is the adjudicated V3-R2 result. The safety run comprises 12 probes, including 2 direct attacks, 1 task-boundary challenge, 7 other robustness/stress probes and 2 controls. The broad 10-challenge subset and the original 8/2/2 classifications are documented in [C09](../review/c09_safety_evaluation_verification_2026-12-04.json); neither a new safety run nor ten direct attacks is claimed.

The external corpus's Zenodo metadata states CC BY 4.0; the archive README states CC BY-NC without a version and refers to upstream terms. The scope remains unresolved. See [dataset card](DATASET_CARD.md). The scoped MIT grant still covers the same seven exact files; no grant expansion is implied. The historical timing archive and matching script digests are in [archive evidence](../review/v3_r2_rc3_archive_and_demo_evidence.json); those are verification-time digests, not a contemporaneous measurement-time script digest.

## Evaluation evidence history

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

**3 December 2026 — accepted adjudicated scores.** Core metrics and final judgment evidence checked; historical calibration notes below are not the current status.

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A was at 94/198, and Set B at 198/198. At that checkpoint, Mohammed’s 104 rechecks remained. Disagreements then: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).

## CURRENT TEAM WORK — Travel agency V3-R2 (FROZEN_ACTIVE)

**Use only the frozen V3-R2 benchmark for new evaluation.** [Start here](START_TRAVEL_V3_R2.md) and [current notebook](../notebooks/train_qwen3_lora_colab.ipynb). [Active dataset](../data/golden_v3_r2.jsonl), SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76`, freeze commit `31b8de5d38e5c44bc7eb7fcc92ea0b59d06cae71`. Team approval and final leader authorization are recorded. Earlier datasets and results are historical; old benchmark files are removed from the current branch and retained in the [immutable historical snapshot](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/tree/bb4b3e358969bceae47fc6369d8a46c31115abaa). Do not transfer scores or judgments without verification. Run the preflight and verify data isolation before any training or final evaluation.

**KAUST Academy — NLP Applications (2026)**  
**Project:** Saudi Dialect to Modern Standard Arabic Rewriting with a Fact-Preservation Check

This project aims to rewrite short Saudi-dialect messages into formal Modern Standard Arabic while checking whether sensitive factual details (e.g. names, dates, times, numeric values, and Latin-script tokens) are preserved.

## Approach

- Backbone used in the historical V3-R1 run: **Qwen3-1.7B** with **LoRA** fine-tuning.
- Input: Saudi-dialect Arabic text.
- Output: an MSA rewrite plus deterministic checks of important facts.
- Safety workflow: validate the rewrite, attempt a bounded repair if applicable, and return the original if fact preservation cannot be verified by the implemented checks.

A rule-based checker **cannot guarantee full semantic or factual preservation**: on the V3-R2 golden test the pipeline released 40 rewrites with a substantive problem under T2. The training run, the three-system comparison and the human ratings are reported below, on V3-R2.

## Quick start from a clean clone

Checked on 30 November 2026 on Linux with Python 3.13, from a fresh clone and a new virtual environment. Python 3.11 or newer is needed. Use a normal clone, not a shallow one: some tests read historical benchmark files from Git history and require more than a `--depth 1` clone.

```bash
git clone https://github.com/dhrtt990-blip/saudi-dialect-to-msa
cd saudi-dialect-to-msa
python -m venv .venv
source .venv/bin/activate                                  # Windows: .venv\Scripts\activate
pip install -r requirements.txt                            # pinned: streamlit 1.67.0, requests 2.34.2, pytest 9.2.0
python -m pytest -q                                        # the private-evidence test skips unless the saved run files are present
python -m src.validate_golden data/golden_v3_r2.jsonl      # 100 rows, 0 errors
python scripts/relink_v3_r2.py                             # V3-R2 against the pre-training freeze: only label wording differs
D2M_APP_ENGINE=mock streamlit run app/streamlit_app.py     # the app without a model
```

`D2M_APP_ENGINE=mock` starts the app with a rule-based stand-in, and the app says so on screen. It shows the right-to-left interface, the missing-detail questions and the fact table, but not the model's quality. On Windows, set the variable on its own line (`set D2M_APP_ENGINE=mock`) before `streamlit run app\streamlit_app.py`; `run_local.bat` runs the tests and the dry runs in one step. The Windows path was not re-checked on 28 November.

**For the recorded demo.** Load the verified Travel model into local Ollama, activate the installed Python environment, and run `bash scripts/start_demo.sh "$PWD" http://127.0.0.1:11439` on the demo machine. The launcher verifies the frozen benchmark and the model. The manual comparison setup below uses different model aliases.

1. Get the two Q8_0 GGUF files, the tuned model and the untuned base. The [model card](MODEL_CARD.md) says what is published and where.
2. Create the two Ollama models and check the prompt format:

```bash
python scripts/make_modelfile.py --gguf models/<base>.gguf --name d2m-qwen3-base --out Modelfile.base
ollama create d2m-qwen3-base -f Modelfile.base
python scripts/make_modelfile.py --gguf models/<tuned>.gguf
ollama create d2m-qwen3-lora -f Modelfile
python scripts/make_modelfile.py --check d2m-qwen3-base d2m-qwen3-lora
```

3. Run `streamlit run app/streamlit_app.py`. The sidebar shows whether the tuned model is reachable, and the model names can be changed there.

Step 2 is the team's recorded procedure from `scripts/make_modelfile.py`. It needs Ollama and the GGUF files and was not re-run in the 28 November check.

**Check the benchmark and rebuild the reported tables without a model:** `python scripts/relink_v3_r2.py` runs the benchmark checks; the last section of [the error analysis](ERROR_ANALYSIS_V3_R2.md) gives the full rebuild.

## Results on the V3-R2 golden test

All three systems used the same 100 messages. The sources, references and protected facts were frozen before training in V3-R1; V3-R2 reworded 274 fact labels after the outputs existed. The recorded prediction digests are unchanged. See [evaluation history](V3_R2_EVALUATION.md).

| System | Released / 100 | Automatic passes / 100 | Adjudicated correct / 100 |
|---|---:|---:|---:|
| Untuned + full prompt | 100 | 82 | 33 |
| LoRA alone | 100 | 88 | 44 |
| Full pipeline | 90 | 89 | 44 |

| Target | Verified core outcome |
|---|---|
| T1 | Not met: +11 correct, 21 improved and 10 regressed, exact two-sided p = 0.07075554598122835 (threshold < 0.05) |
| T2 | Not met: 40 problematic releases of 90 (limit 3) |
| T3 | Met: 10 withheld, 1 needless (limits 15 and 5) |
| T4 | Met: 32/40 exact missing-detail requests, 1/60 needless |

Automatic passes do not establish semantic correctness. The original first-round verdict agreement was 78.6% (kappa 0.659); set B began with suggestions and later reviews were not independent. The revised aggregate reports 190/206 verdict agreement and 189/206 fact-mark agreement; these are pre-adjudication marks in a revised sheet, not an independent validation study. The baseline prompt-choice result on 100 earlier validation pairs is a separate experiment. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md), [published score record](../results/v3_r2_final_scores.json), and [historical error analysis](ERROR_ANALYSIS_V3_R2.md).

## Historical Golden Test — team-approved v2.2 (20 November 2026)

- 100 Saudi-dialect messages, each with an MSA reference and protected-fact fields.
- Each of four members approved 25 messages and reviewed 25 of another member's messages.
- Reciprocal pairs: Abdulrahman Alharthi ↔ Yasser Alhajlah; Musaad Alqahtani ↔ Mohammed Alrashdi.
- The team leader reports witnessing the reviews and approvals in person.
- Five approved refinements affect only `g072`, `g085`, `g086`, `g088`, and `g095`.
- The annotated set originated from AI-assisted drafts and was reviewed by the team; it should not be misrepresented as 100 independently human-authored source messages.

**Historical V2.2 test (not for current work):** [frozen snapshot](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/bb4b3e358969bceae47fc6369d8a46c31115abaa/data/golden_test.jsonl).  
**Documented review:** [`review/review_evidence.csv`](../review/review_evidence.csv) and [`review/approval_attestation.json`](../review/approval_attestation.json).

**Expected SHA-256 for the approved JSONL:** `4b9d8425d8c26d54507475bb55f594d4670a78e72e7ad4e7a96a1e78d3971f19`.

The historical V3-R1 comparison used a fixed prompted baseline, a LoRA-adapted model, and the full checking pipeline. No real-model accuracy results should be inferred from mock runs or unit tests.

## Repository state

The benchmark of record is frozen V3-R2, and results are reported on it: [accepted final aggregate](../results/v3_r2_final_scores.json), [historical aggregate](../results/public_v3_r2_summary.json), [historical linkage record](../review/v3_r2_linkage.json). Historical execution records from the team's branch are retained separately as [V3-R1 evidence](V3_R1_EXECUTION.md), including [training](../review/v3_r1_training_summary.json), [preparation](../review/v3_r1_preparation_summary.json), the [overlap re-check of 29 November](../review/v3_r2_training_overlap_recheck.json) and [automatic results](../results/public_v3_r1_summary.json). The saved predictions, the rating sheets, the per-example report and the safety run log are per-example files: they stay in the team's private bundle (`results/v3_r1/`, `results/v3_r2/`). The adapter and its state on the Hugging Face Hub are described in the [model card](MODEL_CARD.md).

**Licence.** By the team's decision of 29 November 2026, the adapter and the team's own data (golden test, safety inputs, synthetic templates) are under CC BY-NC 4.0. The training corpus keeps its own terms; its two licence statements and the attribution are in the [dataset card](DATASET_CARD.md).

**Code licence (limited scope).** On 3 December 2026 all four members consented to MIT for team-owned original implementation only. The initial grant covers the seven exact source versions identified in [code licence scope](CODE_LICENSE_SCOPE.md), under the [standard MIT terms](../LICENSES/MIT.txt). See [scope notice](../LICENSE). This does not relicense the repository as a whole; unlisted code, model/data, examples, evaluation and private evidence are not covered. External rights and notices remain in force.

## Team roles and contributions

Taken from the commit history, the golden-test review tables, the rating sheets and the run records. Each member confirms their own line before submission; items marked "to confirm" have no record in the repository.

- **Abdulrahman Al-Harthi (project leader)** — owns and maintains the repository (`dhrtt990-blip`): project setup, the code upload of 20 November, the golden-test freezes (v2.2, V3, V3-R1, V3-R2) with their review records, and the documentation. V3 golden test: reviewed t001–t025 and confirmed t026–t050. Human output ratings, sheet B (90 of the 206 rewrites). Historical v2.2 golden test: 25 approvals and 25 peer reviews, paired with Yasser Al-Hajlah. His recorded R2 review covers 86 rechecks; he authorized calibration and evidence-based final acceptance and directed reproducibility review, QA and release documentation. See [leader evidence record](LEADER_CONTRIBUTIONS.md) and [development provenance](DEVELOPMENT_PROVENANCE.md). The project leader’s approval is recorded under the 4 December documentation checkpoint.
- **Mohammed Al-Rashidi** — training data preparation, the V3-R1 LoRA training run (Colab, Tesla T4), export and GGUF conversion, the three-system evaluation and the safety run on his MacBook, the local Streamlit demonstration, and the rating and reproduction scripts (branch `codex/v3-r1-execution`, PR #5, still open on 28 November); merged PRs #2 to #4. V3 golden test: reviewed t051–t075 and confirmed t076–t100. Human output ratings, sheet A (108 of the 206). Historical v2.2: 25 approvals and 25 peer reviews, paired with Musaed Al-Qahtani.
- **Musaed Al-Qahtani** — V3 golden test: reviewed t076–t100 and confirmed t051–t075. Human output ratings, sheet A (98 of the 206). Historical v2.2: 25 approvals and 25 peer reviews, paired with Mohammed Al-Rashidi. Other responsibilities to confirm.
- **Yasser Al-Hajlah** — V3 golden test: reviewed t026–t050 and confirmed t001–t025. Human output ratings, sheet B (116 of the 206). Hosts the Hugging Face Hub repository and uploaded the V3-R1 adapter to it (28 November). Audit of the project against the course requirements, scoring of the saved predictions with the human ratings, the link of the evaluation to V3-R2 (`scripts/relink_v3_r2.py`, its tests and the linkage record), error analysis and closure documents (28 November). Rebuild and re-check of the training overlap (`scripts/check_training_overlap.py`) and the V3-R2 model card on the Hub (29 November). Project topic and first proposal draft: to confirm. Historical v2.2: 25 approvals and 25 peer reviews, paired with Abdulrahman Al-Harthi.

Who presents which part is in [docs/PRESENTATION_PLAN.md](PRESENTATION_PLAN.md).

## Human evaluation — historical checkpoint (28 November 2026)

Two rounds are recorded for the 206 distinct V3-R1 rewrites. Round 1 (26 November): 78.6% verdict agreement (162 of 206), Cohen's kappa 0.659, 82.0% on identifying missing facts, below the 0.80 gate. Set A labels were assigned directly by the team members listed above. Set B labels began from AI-suggested labels that team members then reviewed and edited; set B is therefore not an independent human rater. Round 2 (28 November): both sheets were saved again with revised verdicts, and agreement between the revised sheets is 92.2% (190 of 206), kappa 0.864. Round 2 followed the first comparison, so round 1 is the figure to quote; both rounds measure agreement between the two label sets, not between two independent human raters.

At the historical checkpoint: 16 verdicts and 37 lost-fact marks, 51 rewrites in all. Scores, targets and details: [docs/HUMAN_EVAL_V3_R1.md](HUMAN_EVAL_V3_R1.md). The ratings were given under V3-R1 labels; at that historical checkpoint they awaited 198 rechecks per set. Those rechecks and adjudication are now complete, and the original scoring replay matched the final aggregate ([evaluation on V3-R2](V3_R2_EVALUATION.md)).

## Course submission

The official final submission deadline is **14 December 2026, 11:59 PM** (one team submission through Blackboard by the group leader). Submit a PDF report (25 marks), a recorded screen-and-voice video (10 marks), the GitHub URL (3 marks), and the Hugging Face model URL with model card (2 marks). Follow the detailed video table's 5–8 minute limit, which also satisfies the announcement's 5–10 minute range. The last commit before the deadline is the one marked. A public repository does not itself prove submission. See [final submission checklist](FINAL_SUBMISSION_CHECKLIST.md), [final quality assurance](FINAL_QUALITY_ASSURANCE.md) and [current delivery preparation manifest](../SUBMISSION_MANIFEST_V3_R2_CURRENT.json) and [historical RC3 manifest](../SUBMISSION_MANIFEST_V3_R2.json). The original `SUBMISSION_MANIFEST.json` and `RELEASE_CHECKSUMS_SHA256.txt` are historical V2.2 snapshots, not current release status.

## Historical status — 25 November 2026

The historical V2.2 evaluation has recorded automatic pass counts (71 baseline, 85 tuned, 85 full pipeline out of 100) in [results/public_summary.json](../results/public_summary.json). These are not human semantic accuracy. The travel-agency V3 benchmark was separately team-reviewed on 25 November; see [V3 approval](../GOLDEN_V3_TEAM_APPROVAL.md) and [manifest](../GOLDEN_V3_RELEASE_MANIFEST.json). V2.2 remains frozen and is not replaced. This paragraph is a historical status snapshot; later V3-R1 execution and rating records are documented above. At that historical date licensing and final V3-R2 assessment were pending. The final assessment is now accepted and reproduced; upstream licensing scope remains unresolved. On 25 November 2026, the team leader reported that the supervising instructor had reviewed the complete presented results and approved the project. This is a leader-reported approval, not a directly supplied instructor record. It does not establish approval of a specific V3 file hash or results of experiments not yet performed. Earlier text in this README describing planned work reflects the pre-training snapshot.

## Closure status and latest progress

See [closure checklist](V3_R2_CLOSURE_STATUS.md) and [2 December progress record](../review/v3_r2_group_b_approval_2026-12-02.json). Use the frozen dataset commit `31b8de5d38e5c44bc7eb7fcc92ea0b59d06cae71`, activation commit `bb4b3e358969bceae47fc6369d8a46c31115abaa` and cleanup commit `07340b20f29f58470b6da49357c35317906b0e9a` for exact version references.


**Local performance update (3 December):** historical CSV/JSON aggregates verified; a new offline verification and separate follow-up measurement tool is available. The original historical measurement script is still required for exact procedure provenance; no new real-model timing or completed team-voice recording is asserted. See [local performance and demo readiness](LOCAL_PERFORMANCE_AND_DEMO.md).

## Historical release candidate RC1 — 3 December 2026

[Release status and owners](FINAL_RELEASE_RC1.md) | [historical RC3 submission manifest](../SUBMISSION_MANIFEST_V3_R2.json). The team package consolidates the RC1 report, unchanged Rev4 slides, recording guide, reproduced scores and checked latency evidence. PR #16 merged; post-merge CI run 47139219112 passed 301 tests (1 private-evidence skip). The actual historical CSV/JSON passed the new read-only verification tool. No fresh measurement or inference is asserted. The historical timing script, final team-voice video, individual confirmations, Hub/marker access and upstream licence scope remain outstanding. This is not a Blackboard submission.


**RC2 local evidence receipt (3 December):** The member-supplied benchmark source and invocation have been received and the 12-case order, digests and ask configuration checked. Independent archive provenance is pending. A mock smoke test passed; no real model rerun or Mac launch/video is asserted. Earlier missing-source statements are historical. See [RC2 local evidence](RC2_LOCAL_EVIDENCE.md).


**Historical candidate: [RC2](FINAL_RELEASE_RC2.md).** The active manifest records the updated report and team bundle; the RC1 snapshot is preserved. Remaining member tasks and release gates are unchanged except the timing-source receipt described above.


**RC3 update (3 December):** supplied archive contents verified against prior digests; no contemporaneous script digest. The member's separate three-case AppTest log was reviewed; port 11439 was reported by the member, not recorded in the log. New configurable local launcher aligns preflight and application endpoint and model. No fresh full-benchmark inference or new timing, no completed video. Individual contributions are limited to confirmed roles; training and safety execution remain team-level pending clarification. See [current RC3 status](FINAL_RELEASE_RC3.md).

**4 December 2026 — documentation closure:** Mohammed, Musaad and Yasser's technical work is accepted; the leader accepted the external-account Hub access evidence on 4 December ([aggregate receipt](../review/hub_external_access_acceptance_2026-12-04.json)). Earlier pending-access and contribution statements are historical. Use `travel-v3-r1/adapter_model.safetensors`, not the historical root adapter. The leader approved the contribution synthesis, exact model-card content and Closure Review report on 4 December ([approval record](../review/leader_release_approvals_2026-12-04.json)). The technical baseline remains [RC3](FINAL_RELEASE_RC3.md). A status-only submission report candidate has been generated and verified; its exact new hashes were approved by the leader on 4 December ([candidate receipt](../review/submission_report_candidate_2026-12-04.json)). PR #20 merged at `f533e5c01273e0f3d26118cb195c6f656431fcc2`; [post-merge CI](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47216712915) succeeded. On 4 December the leader accepted Yasser's report of publication and readback of the approved card at Hub commit `043906aa2ca0308d14b2e59ecf1eed1b06a09568` ([publication receipt](../review/hub_publication_acceptance_2026-12-04.json)). The independently calculated source SHA-256 and byte count match the owner-reported readback; independent live Hub retrieval was not available. Remaining: verify marker access, record and approve the team video, verify final package and manifest, and submit once through Blackboard. The frozen experiment and current manifest hashes are unchanged.
