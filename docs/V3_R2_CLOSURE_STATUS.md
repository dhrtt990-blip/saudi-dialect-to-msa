# V3-R2 closure checklist — updated 3 December 2026

**Evidence status — 3 December 2026.** PR #11 reports completed re-checks (198/198 per set) and zero open disputes. Its published aggregate is internally consistent, but the final private rating sheet, Mohammed's 104-row workbook, adjudication decisions, and the scoring log have not yet been received for independent reproduction. Treat the scores as team-reported adjudicated results pending this evidence check; do not present them as independently verified. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md) and [published scores](../results/v3_r2_final_scores.json).

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; Mohammed's 104 re-checks remain. Current disagreements: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).


## Version and evidence

- Active dataset: `data/golden_v3_r2.jsonl`, 100 records, 335 labels, SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76`.
- Data commit: `31b8de5d38e5c44bc7eb7fcc92ea0b59d06cae71`; activation: `bb4b3e358969bceae47fc6369d8a46c31115abaa`; cleanup: `07340b20f29f58470b6da49357c35317906b0e9a`.
- Historical evidence source: `16763e6ac46bdaf9ed67864c1df92f401bbcdd51`. Five aggregate JSON records are copied byte-for-byte. The historical execution narrative is preserved with a dated context note. The four team documents were updated for current status. No older benchmark or private weights are reintroduced.
- R1 training record: 8,613 train, 957 validation, 1,078 steps, two epochs; saved adapter digest `2ace6f366dfc35192385ade92d2548e57250ae6c419d07d4039e5257e49d5aa8`. This digest is for the recorded adapter artifact, not assumed to be the ZIP digest.
- Automatic passes on V3-R2: 82/100 untuned, 88/100 tuned, 89/100 pipeline, row by row the same as on V3-R1 ([evaluation on V3-R2](V3_R2_EVALUATION.md)). Not human correctness.

## Outstanding evidence and acceptance criteria

| Item | Status | Required evidence |
|---|---|---|
| V3-R2 data freeze | Complete | Recorded digest and commit |
| Historical aggregate evidence | Integrated | Exact source commit, preserved records |
| Human evaluation | PR #11 reports A 198/198, B 198/198 and zero open disputes; aggregate consistency checked. | Obtain Mohammed's 104 answers, final 206-key sheet, adjudication decisions, t096/t100 records and replay log; verify prior approved marks preserved. |
| T1–T3 | Published: T1 and T2 not met; T3 met. | Independently reproduce from final private judgments before certification. |
| T4 | Met on V3-R2: 32/40 exact, 1/60 needless, recomputed on the V3-R2 file | — |
| 12 safety cases | Per-case outcomes documented from the run log ([safety cases](SECURITY_CASES.md)) | The team confirms each reading |
| Prediction files | The three files match their recorded SHA-256 digests and the team's `R2_predictions_*` files; scored on V3-R2 after the equivalence checks ([linkage record](../review/v3_r2_linkage.json)) | State whether the `R2_predictions_*` files come from a fresh run |
| Adapter | Archive verified on 28 November; adapter uploaded to `travel-v3-r1/` on the Hub with the recorded SHA-256 ([model card](MODEL_CARD.md)); licence CC BY-NC 4.0 chosen on 29 November; the model card replaced the first run's card on the Hub on 29 November (Hub commit `61a9f22`, [record](../review/v3_r1_adapter_publication.json)) | — |
| Licence | Decided by the team on 29 November: CC BY-NC 4.0 for the adapter and for the team's own data, the stricter of the two corpus statements read on 28 November ([dataset card](DATASET_CARD.md)) | Decide whether the per-example files are published under it. The corpus README's remark on upstream API terms is not settled by the choice |

Do not copy suggested judgments into final human columns or claim independent agreement from the historical assisted set. Do not transfer predictions to R2 by changing the digest in their metadata; verify source/reference equivalence, original prediction checksums, output identity, evaluator version and the label-dependent keys. `scripts/relink_v3_r2.py` checks the field identity of the two files, the prediction digests and the key mapping, and that every score which does not depend on label wording equals the V3-R1 scoring. It scores with the current `src/evaluate.py` and leaves the prediction files and their run record untouched. A fresh run is reported by the team and byte identity was recorded in the linkage documentation; this audit did not rerun the models. The per-example files are in the team's private bundle (`results/v3_r1/`, `results/v3_r2/`). The carried-over counts are historical; the new aggregate is team-reported until row-level evidence is checked.
