# V3-R2 closure checklist — updated 2 December 2026

**Current progress — 2 December 2026 (after the set B checkpoint).** V3-R2 key-fact re-checks: set B 198/198 (Yasser 112, Abdulrahman 86); set A 94/198 (Musaad 94, Mohammed 104 pending). The team leader reports that Musaad checked and approved his proposed answers under the leader's supervision. This is human-approved review of initial suggestions, not a new independent blind assessment. The team's original `apply` command accepted all 94 answers and preserved all other rows and the 198 set B answers. Across 206 rated outputs there are currently 16 open verdict disagreements, 25 open lost-fact disagreements, no overlap (41 distinct rewrites), plus the t100 word-list decision. Confirm t096 on the actual output; regenerate adjudication after Mohammed's re-check. These are intermediate counts, not final scores. Earlier tables and public scoring aggregates are retained as their dated provisional snapshots. See the [current approval record](../review/v3_r2_musaad_approval_2026-12-02.json).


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
| Human evaluation | Set B complete (198/198); set A accepted 94/198, all of Musaad's assigned re-checks. At this checkpoint 41 distinct unsettled rewrites plus one word-list decision; system scores remain provisional. | Mohammed's 104 re-checks; confirm t096, regenerate the joint adjudication sheet, settle `final` and `facts_lost_final` and t100, then run the team's `apply` and `relink` commands. |
| T1–T3 | On the carried-over ratings: T1 not met and open, T2 not met, T3 within its limits ([error analysis](ERROR_ANALYSIS_V3_R2.md)). Listed as pending in the V3-R2 aggregate | Re-check and settle, then score the V3-R2 sheet without changing the targets |
| T4 | Met on V3-R2: 32/40 exact, 1/60 needless, recomputed on the V3-R2 file | — |
| 12 safety cases | Per-case outcomes documented from the run log ([safety cases](SECURITY_CASES.md)) | The team confirms each reading |
| Prediction files | The three files match their recorded SHA-256 digests and the team's `R2_predictions_*` files; scored on V3-R2 after the equivalence checks ([linkage record](../review/v3_r2_linkage.json)) | State whether the `R2_predictions_*` files come from a fresh run |
| Adapter | Archive verified on 28 November; adapter uploaded to `travel-v3-r1/` on the Hub with the recorded SHA-256 ([model card](MODEL_CARD.md)); licence CC BY-NC 4.0 chosen on 29 November; the model card replaced the first run's card on the Hub on 29 November (Hub commit `61a9f22`, [record](../review/v3_r1_adapter_publication.json)) | — |
| Licence | Decided by the team on 29 November: CC BY-NC 4.0 for the adapter and for the team's own data, the stricter of the two corpus statements read on 28 November ([dataset card](DATASET_CARD.md)) | Decide whether the per-example files are published under it. The corpus README's remark on upstream API terms is not settled by the choice |

Do not copy suggested judgments into final human columns or claim independent agreement from the historical assisted set. Do not transfer predictions to R2 by changing the digest in their metadata; verify source/reference equivalence, original prediction checksums, output identity, evaluator version and the label-dependent keys. `scripts/relink_v3_r2.py` checks the field identity of the two files, the prediction digests and the key mapping, and that every score which does not depend on label wording equals the V3-R1 scoring. It scores with the current `src/evaluate.py` and leaves the prediction files and their run record untouched. Output identity after a fresh run is a separate check (`--compare`) that needs the demo machine and was not made. The per-example files are in the team's private bundle (`results/v3_r1/`, `results/v3_r2/`). The carried-over human counts remain provisional until the re-check is complete.
