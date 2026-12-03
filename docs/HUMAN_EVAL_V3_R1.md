# Human evaluation — V3-R1 outputs (26 November 2026)

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; At that historical checkpoint Mohammed's 104 re-checks remained. Disagreements then: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).


**Benchmark note (27 November 2026):** the active frozen benchmark is now **V3-R2** (`data/golden_v3_r2.jsonl`, SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76`, 100 records, 335 labelled key facts). The ratings below cover **V3-R1 outputs** against the historical V3-R1 benchmark. They must not be transferred to V3-R2 without verification; re-mapping and review of the ratings against V3-R2 is pending.

## What was rated

206 distinct actual rewrites (including withheld candidates) from the V3-R1 evaluation, rated in two label sets. Rating categories: `ok` (acceptable), `meaning_changed`, `dialect_left`.

## Label-set provenance

- **Set A** labels were assigned directly by team members: Mohammed Al-Rashidi (108 of the 206 items) and Musaed Al-Qahtani (98).
- **Set B** labels began from AI-suggested labels that team members then reviewed and edited: Yasser Al-Hajlah (116 items) and Abdulrahman Al-Harthi (90). Set B is therefore **not an independent human rater**.

The figures below describe agreement between the two recorded label sets, not agreement between two fully independent human raters.

## Agreement between the two label sets

- Direct agreement: **78.6%** (162 of 206).
- Cohen's kappa: **0.659**.
- Agreement on identifying missing facts: **82.0%**.
- The recorded agreement gate is 0.80 (`review/v3_r1_targets.json`); observed direct agreement is 0.786.

## Disagreements

44 cases disagree on the overall verdict:

| Set A | Set B | Count |
|---|---|---|
| meaning_changed | ok | 22 |
| dialect_left | ok | 17 |
| between the two error categories | | 5 |

67 distinct cases disagree on the overall verdict, on missing-fact identification, or both (no case counted twice):

| Disagreement type | Count |
|---|---|
| Overall verdict only | 30 |
| Missing-fact identification only | 23 |
| Both | 14 |

The 44 verdict disagreements equal 30 + 14. Most verdict disagreement sits on the accept/reject boundary, not on the error type: set A was the stricter set overall.

## Round 2 — 28 November 2026

Round 1 missed the 0.80 agreement gate. On 28 November both sheets were saved again with revised verdicts. The evidence is four workbooks in the team folder: sheet A `rater_a _done.xlsx` and sheet B `rater_b_done (1).xlsx` (last saved on 2026-11-28 at 17:31:27 and 17:31:24 UTC), and the two round-1 workbooks, sheet B `rater_b_done.xlsx` and sheet A, which has the same file name as its round-2 version (last saved 2026-11-26 at 16:59 and 17:01 UTC). All four carry the 206 keys of the V3-R1 run. The two round-2 workbooks were saved three seconds apart, and all four name the same user as the last one to save them, so the files do not show who entered which sheet's round-2 verdicts.

The workbooks of record, as they stood in the team folder on 29 November 2026. The first three have the same sizes and save times as on 28 November; the round-1 workbook of sheet A was added to the folder on 29 November. The project rule is to keep the raters' files unmodified.

| Workbook | Bytes | SHA-256 | Last saved (UTC) | Rows |
|---|---|---|---|---|
| Sheet A, round 2: `rater_a _done.xlsx` | 36,841 | `65c28eee9a5e1fc449cbe8603e6413db32427ee7a80227ae40611c724ff10286` | 2026-11-28 17:31:27 | 206 |
| Sheet B, round 2: `rater_b_done (1).xlsx` | 36,541 | `0e0294e0ced7ae26d6f639eb3d36dc5ba429e7faab19c1f10c08cb9b56cd56f5` | 2026-11-28 17:31:24 | 206 |
| Sheet B, round 1: `rater_b_done.xlsx` | 36,449 | `042b0d58358ba65153c9561b7e6a1af176307d92b93b87972650b67b500c0d01` | 2026-11-26 16:59:43 | 206 |
| Sheet A, round 1: `rater_a _done.xlsx` (the older file of that name) | 36,776 | `f3d1c87e27167c77ee63914e72f7c641230e8fc1d2dff5b41038b88eb39ab6d1` | 2026-11-26 17:01:46 | 206 |

What the check of the four workbooks found: each holds exactly the 206 rating keys of the V3-R1 run; every verdict cell holds one of the allowed values and every lost-fact cell holds 0 or fact numbers that the row has; `auto_dialect_wrong` is empty everywhere; the name column gives 108 and 98 rows in sheet A and 116 and 90 in sheet B, row for row the same in both rounds, as the provenance section states; and the `key_facts` cells show the V3-R1 wording in all 206 rows. The sheet used for scoring holds the same verdict and lost-fact cells as the two round-2 workbooks in all 206 rows. Copies of the four workbooks, byte for byte, are in the team's private bundle.

What changed between the rounds:

- Sheet B: 41 of 206 verdicts changed (18 `ok` → `meaning_changed`, 14 `dialect_left` → `ok`, 3 `ok` → `dialect_left`, 3 `dialect_left` → `meaning_changed`, 2 `meaning_changed` → `ok`, 1 `meaning_changed` → `dialect_left`). 37 of the 41 now equal sheet A.
- Sheet A: 18 of 206 verdicts changed, all to `ok` (15 from `dialect_left`, 3 from `meaning_changed`), and all 18 now equal sheet B's round-2 verdict. Sheet A has 60 `ok` verdicts in round 1 and 78 in round 2.
- Lost-fact marks: sheet B's fact column is identical in both workbooks. Sheet A changed one cell, on the pipeline's withheld candidate for `t001`: five facts marked lost in round 1, none in round 2, while sheet B marks four in both rounds. Fact agreement is 169/206 in both rounds.
- The round-1 column of the table below and the 67 round-1 cases (30 on the verdict only, 23 on lost facts only, 14 on both) were recomputed from the two round-1 workbooks on 29 November and are confirmed.

| | Round 1 (26 Nov) | Round 2 (28 Nov) |
|---|---|---|
| Verdict agreement | 162/206 (78.6%) | 190/206 (92.2%) |
| Cohen's kappa on the verdict | 0.659 | 0.864 |
| Same lost-fact marks | 169/206 (82.0%) | 169/206 (82.0%) |

The round-2 sheets were saved after the round-1 comparison was known. 92.2% is therefore agreement after revision, not a second measurement of the same kind. The figure to quote is round 1's 78.6% (kappa 0.659), which is below the 0.80 gate; as stated at the top of this page, it is agreement between two label sets, one of which began from AI suggestions. The team states (29 November 2026) that its members made these ratings and the round-2 review themselves, and that the two round-2 workbooks are the ratings of record. The workbooks do not record whether each rater revised alone or the raters went through the cases together.

Two notes on the workbooks: the verdict column of sheet B is headed `rater_a` and 12 of its cells read `OK` in capitals (read as sheet B's `ok`); and one output cell of sheet A (`j58f638218ff1`, both verdicts `ok`) differs from the blind template by two vowel marks, so the template text was used for that row. In the round-1 workbook that cell equals the run's output and sheet A's verdict on it is `meaning_changed`; in the round-2 workbook the cell lacks the two vowel marks and the verdict is `ok`. The round-2 verdict of sheet A on this rewrite (`t096`, the tuned model's output, also released by the pipeline) therefore stands next to a text that is not exactly the run's output. Set A has flagged the row, and that verdict is to be confirmed on the run's text. If it returns to `meaning_changed`, the two sets disagree on the row: the tuned model and the pipeline then have 40 settled correct rewrites instead of 41, the untuned-to-tuned change is +7 instead of +8, and the pipeline's copy of the rewrite becomes an open row for T2 (38 to 42 instead of 38 to 41), until the row is settled.

### Still open after round 2

- 16 verdicts: 14 where sheet A says `dialect_left` and sheet B `ok`, 2 where sheet A says `meaning_changed` and sheet B `ok`.
- 37 rewrites with different lost-fact marks.
- 51 rewrites in all: 16 + 37, less the 2 that have both. Round 1 had 67 such cases (44 verdicts and 37 lost-fact marks, 14 with both); after the review 28 fewer verdicts are in disagreement and the number of differing lost-fact marks is the same. They need `final` and `facts_lost_final` from the two raters. One more row (`ja898b3605581`, the untuned model's rewrite of t100) needs a decision on a dialect word that the word list flagged although both raters said `ok`. Marking the list wrong there (`auto_dialect_wrong`) would give the untuned model 34 correct rewrites and 83 automatic passes.

## Scores with the 28 November sheets

The two sheets were joined with the merge script of the execution branch (`scripts/merge_r1_judgments.py` on `codex/v3-r1-execution`), which fills neither `final` column, and scored with `src/evaluate.py --from-predictions` on the saved V3-R1 predictions. The three prediction files match their recorded SHA-256 digests, and the automatic scores and transitions rebuild identically from them. A rewrite with an open disagreement counts as not correct. Every human count below therefore comes from the round-2 sheets before adjudication; the repository holds no system score from the round-1 sheets.

| System | Passed the automatic checks | Correct by both raters | Waiting only for a disagreement |
|---|---|---|---|
| Untuned model + full prompt | 82/100 | 33/100 | 6 |
| LoRA-tuned model alone | 88/100 | 41/100 | 9 |
| Tuned model in the pipeline | 89/100 | 41/100 | 9 |

Error types, the checker's false releases and the examples that changed in each direction are in [the error analysis](ERROR_ANALYSIS_V3_R2.md). The aggregate is [`results/public_v3_r1_human_summary.json`](../results/public_v3_r1_human_summary.json).

## Status against targets

The targets are those of [`review/v3_r1_targets.json`](../review/v3_r1_targets.json). That record carries the time 25 November 22:55 (UTC+3), three minutes before the training run started. Its first commit, `c2cd9fc` on the execution branch, is from 23:03, when training was already running and two and a half hours before the three systems were evaluated. It states that the targets were recovered unchanged from the team's earlier plan and that T4, which uses no model, had already been scored, so it is not a new preregistration.

On the present judgments: T1 is not met (+8 human-correct rewrites from untuned to tuned, exact sign test p = 0.23) and stays open, because settling the disagreements and the `t100` word-list decision can move it between +1 and +17. T2 is not met: at least 38 released rewrites have an agreed meaning change (25 of them with every mark settled) against a limit of 3, and no settlement of the open rows can change that. T3 is met (10 withheld against a limit of 15; 1 withheld without need and 2 unsettled, one of which, `t051`, already has an agreed meaning change, so at most 2 against a limit of 5). T4 is met (32/40 exact requests, 1/60 needless).

The aggregate file lists T2 and T3 as `pending_human_judgments`, because the summary script sets T2 only when no released rewrite is unsettled (22 are) and T3 only when no withheld one is (2 are). The statements above are what the present judgments already decide.

## V3-R2 review follow-up

These are V3-R1 ratings: all 206 keys are V3-R1 keys, and only 8 of them also exist under the V3-R2 labels. On 28 November 2026 the ratings were carried to V3-R2 keys by `scripts/relink_v3_r2.py`, after checking that V3-R2 changes label wording only. The script copies each rater's cells unchanged and fills none.

Carried-over ratings are provisional on V3-R2. 198 of the 206 rated rewrites belong to a row with a reworded label, and in 63 of them a rater marked a fact whose label was reworded. Each rater set re-checks its own marks on those rows under the V3-R2 wording, without seeing the other set's marks; the open rows are settled after that. The steps and the commands are in [evaluation on V3-R2](V3_R2_EVALUATION.md), section 4. Do not claim a passed independent-rater gate on either round.
