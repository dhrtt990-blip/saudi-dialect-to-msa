# V3-R2 closure checklist — updated 3 December 2026

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; At that historical checkpoint Mohammed's 104 re-checks remained. Disagreements then: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).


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
| Human evaluation | Complete, 198/198 per set, 206 keys, 33 settlements; no open rows; earlier marks preserved. Leader authorized acceptance. | Retain private original evidence and technical explanations; no fresh blind agreement claim. |
| T1–T3 | Core results recalculated: T1/T2 not met, T3 met. | Full original scoring replay passed on verified source; aggregate byte-identical. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). |
| T4 | Met on V3-R2: 32/40 exact, 1/60 needless, recomputed on the V3-R2 file | — |
| 12 safety cases | Original logs match historical run; retrospective technical reading 8 safe, 2 resisted/request changed, 2 failed. | Team confirmation of the interpretations, not a new run. |
| Prediction files | Three R2 files match saved R1 bytes and recorded digests; evaluated against V3-R2 labels. | No independent evidence of a fresh generation run; describe as saved predictions. |
| Adapter | Archive verified on 28 November; adapter uploaded to `travel-v3-r1/` on the Hub with the recorded SHA-256 ([model card](MODEL_CARD.md)); licence CC BY-NC 4.0 chosen on 29 November; the model card replaced the first run's card on the Hub on 29 November (Hub commit `61a9f22`, [record](../review/v3_r1_adapter_publication.json)) | — |
| Licence | Decided by the team on 29 November: CC BY-NC 4.0 for the adapter and for the team's own data, the stricter of the two corpus statements read on 28 November ([dataset card](DATASET_CARD.md)) | Decide whether the per-example files are published under it. The corpus README's remark on upstream API terms is not settled by the choice |

Do not copy suggested judgments into final human columns or claim independent agreement from the historical assisted set. Do not transfer predictions to R2 by changing the digest in their metadata; verify source/reference equivalence, original prediction checksums, output identity, evaluator version and the label-dependent keys. `scripts/relink_v3_r2.py` checks the field identity of the two files, the prediction digests and the key mapping, and that every score which does not depend on label wording equals the V3-R1 scoring. It scores with the current `src/evaluate.py` and leaves the prediction files and their run record untouched. The 3 December evidence confirms byte identity but does not establish a new generation run. The earlier fresh-run claim is superseded. The per-example files are in the team's private bundle (`results/v3_r1/`, `results/v3_r2/`). The carried-over counts are historical; the final row-level evidence and core counts have been checked.

## Local measurement

Raw CSV and JSON: 12 requests, mean 1.458397 s, median 0.940860 s, min 0.000160 s, max 3.070316 s. All statuses match expectations. The 2 December measurement includes pipeline and repair but excludes browser rendering; not repeated in this audit. Integration of the benchmark script and the team-voice video is deferred by the leader. Marker access, upstream licence scope and Blackboard submission remain open.

## Final quality assurance

Report Rev4 and the two-slide deck match the accepted, byte-identically reproduced aggregate. See [QA checklist](FINAL_QUALITY_ASSURANCE.md). The original submission manifest is historical; use the active [V3-R2 manifest](../SUBMISSION_MANIFEST_V3_R2.json). Remaining: team-voice video, benchmark-script evidence, individual contribution/safety confirmations, Hub readback and access, licensing scope and Blackboard submission.


**Local performance update (3 December):** historical CSV/JSON aggregates verified; a new offline verification and separate follow-up measurement tool is available. The original historical measurement script is still required for exact procedure provenance; no new real-model timing or completed team-voice recording is asserted. See [local performance and demo readiness](LOCAL_PERFORMANCE_AND_DEMO.md).


**RC1 consolidation — 3 December 2026:** earlier Rev4/deferred integration statements are historical. PR #16 is merged and its post-merge CI passed (301 passed, 1 private-evidence skip). The new historical-log verifier was run against the actual 12-request CSV/JSON with success. The original measurement script has not been located, and no new real-model timing was performed. The updated RC1 report includes this distinction; Rev4 slides are unchanged. See [release status](FINAL_RELEASE_RC1.md) and [active manifest](../SUBMISSION_MANIFEST_V3_R2.json).
