# Evaluation on the V3-R2 golden test

**Evidence status — 3 December 2026.** PR #11 reports completed re-checks (198/198 per set) and zero open disputes. Its published aggregate is internally consistent, but the final private rating sheet, Mohammed's 104-row workbook, adjudication decisions, and the scoring log have not yet been received for independent reproduction. Treat the scores as team-reported adjudicated results pending this evidence check; do not present them as independently verified. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md) and [published scores](../results/v3_r2_final_scores.json).

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; Mohammed's 104 re-checks remain. Current disagreements: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).


The numbered sections below are a historical snapshot dated 28 November 2026; their provisional counts and open items are not the 3 December aggregate. V3-R2 is the benchmark of record: every result of this project is reported on it. This page says what V3-R2 is, why the saved predictions hold for it, which numbers are final and which still wait for the raters.

## Current published aggregate (PR #11)

| System | Released / 100 | Automatic passes / 100 | Reported human-correct / 100 |
|---|---:|---:|---:|
| Untuned + full prompt | 100 | 82 | 33 |
| LoRA alone | 100 | 88 | 44 |
| Full pipeline | 90 | 89 | 44 |

| Target | Outcome reported in PR #11 |
|---|---|
| T1 | Not met: +11 correct, 21 improved and 10 regressed, exact two-sided p = 0.07075554598122835 (threshold < 0.05) |
| T2 | Not met: 40 problematic releases of 90 (limit 3) |
| T3 | Met: 10 withheld, 1 needless (limits 15 and 5) |
| T4 | Met: 32/40 exact missing-detail requests, 1/60 needless |

The public score file is preserved byte-for-byte. The earlier sections below remain a historical record of the methodology and pre-adjudication state. The final private sheet and scoring log are necessary before certifying the reported settlement.

## 1. The benchmark

| | V3-R2 (benchmark of record) | V3-R1 (the file the systems ran on) |
|---|---|---|
| File | `data/golden_v3_r2.jsonl` | `data/golden_v3_r1_candidate.jsonl`, in the repository history |
| SHA-256 | `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76` | `e1dbff1b7a8045dc061a622b1233d2ccee8ef4b5901202a2f6391e9c906ef8e6` |
| Committed | labels `7e6ba31`, 27 November 00:08; final file `f9715a6`, 02:31; on `main` in `31b8de5`, 02:34 | `1d51d13`, 25 November 22:28; on `main` in `51127bd`, 22:35 |
| Relative to the run | after training and after the outputs existed | 23 minutes before training started (22:58); the systems were evaluated on 26 November, 01:33 to 01:37 |

Times are UTC+3. The release record is [`review/v3_r2_release.json`](../review/v3_r2_release.json).

What changed from V3-R1 to V3-R2, compared row by row by `scripts/relink_v3_r2.py`:

| Field | Rows identical (of 100) | Read by |
|---|---|---|
| `source` (the customer message) | 100 | the models, the pipeline, every automatic check, the training-overlap filter |
| `must_keep` (protected facts) | 100 | the pipeline's fact check, the automatic fact comparison |
| `reference` | 100 | the copied-input check, the descriptive overlap score, the training-overlap filter |
| `missing` (missing-detail labels) | 100 | the missing-detail rule (T4) and the guessing and deployed-system tables |
| `topic`, `notes`, `control`, `reviewed_by`, `confirmed_by` | 100 | nothing that is scored |
| `key_facts` (labels the raters mark) | 4 | the rating keys and the key-fact statistics |
| `drafted_by` | removed in V3-R2 | nothing that is scored |

274 of the 335 key-fact labels were reworded, in 96 rows. Every row keeps the same number of labels in the same order, so a fact number means the same fact in both files.

Two digests summarise the identity. Each is the SHA-256 of the listed fields of all 100 rows, and each is the same for both files:

- what the models and the pipeline read (`source`, `must_keep`): `7a8f1679b5beb59e77397842c0b0e73beab31ae61e5404feff68c28ab513551e`
- what the checks read (`source`, `reference`, `must_keep`, `missing`): `3587ae68ea2eabbc48867555257b29f2a20e1a6c1435f78124b9e71119b77cca`

What this does and does not show: the 100 test messages, their references and their protected facts were fixed before training, and the GitHub merge of V3-R1 (`51127bd`, 22:35) is the evidence. The wording of the key-fact labels was revised afterwards, when the outputs already existed. That revision cannot change an automatic score. It can change how a rater marks a lost fact, which is why section 4 treats the human ratings as provisional.

## 2. The predictions

The three systems rewrote the 100 messages once, on 26 November 2026 (run record created 2026-11-25T22:37:15Z), through Ollama on the Q8_0 GGUF files named in the [model card](MODEL_CARD.md). No model was run again for this page.

| System | Prediction file SHA-256 |
|---|---|
| Untuned model + full prompt | `36d5092ba1fdf8ad6674d52873ac4093103d596914aaefc0e85ecb7dc668e20c` |
| LoRA-tuned model alone | `91adf0eadc99035cdfc3375230609e2930d558ebbd126f226f7dac78df9ab752` |
| Tuned model in the pipeline | `de1d4d533d8d2f1600b70bdb1eb100625f5881b564c0148ce156370dc14bc4fe` |

These are the digests the run recorded in `results/public_v3_r1_summary.json`. The files hold for V3-R2 because a model is given only `source`, and the pipeline only `source` and `must_keep`, and both are identical in the two files. The run record of the files is left as it is: it still names V3-R1. The link to V3-R2 is recorded separately in [`review/v3_r2_linkage.json`](../review/v3_r2_linkage.json).

The team's private folder holds three files named `R2_predictions_*.jsonl`. They are byte-identical to the files above (same three digests). The comparison record next to them reports, for each system, 100 of 100 identical outputs, release decisions and statuses, and 206 rating keys of which 8 are unchanged. The scripts here reproduce those counts. The member who made them states (29 November 2026) that they come from a fresh local run of the three systems on the frozen V3-R2 file, which he then compared with the V3-R1 files byte for byte. The byte identity is confirmed here by digest. A stdout log of that evaluation, added to the team folder on 29 November (`R2_evaluation_stdout.log`, 477 bytes, SHA-256 `6b272512e9b920eb479a0c5b7b5654545495115ddea25ccb3efc38467af010ab`), shows the evaluator's closing summary with no ratings applied and the automatic counts given below: 82, 88 and 89 passes, 10, 11 and 0 released rewrites with a fact difference, questions on 33 of 40 incomplete messages and 1 needless question in 60. The fresh run itself remains his statement: it was not repeated for this page, the evaluator prints the same closing summary after a fresh run and after scoring saved predictions, the log has no timestamps, and the provenance file next to the files names code commit `16763e6` (the V3-R1 run used `229141e`).

Repeating that run needs the demo machine: the code the member's record names (`16763e6`; the V3-R1 run used `229141e`), the Ollama models `travel-v3-r1-base` and `travel-v3-r1-lora`, and `data/golden_v3_r2.jsonl` as the golden file. Its prediction files are then compared with the saved ones message by message:

```bash
python scripts/relink_v3_r2.py --predictions results/v3_r1 --compare <folder of the fresh run>
```

The comparison passes when the judged text, the release decision and the status are the same for all 100 messages of each system. It also reports whether the rows are identical field by field, which a later version of the code can change without changing a rewrite.

## 3. Automatic results on V3-R2

These are final, with one exception stated below the table.

| | Untuned + full prompt | Tuned alone | Tuned in the pipeline |
|---|---|---|---|
| Released | 100 | 100 | 90 |
| Withheld | 0 | 0 | 10 |
| Passed the automatic checks | 82 | 88 | 89 |
| Released with a fact difference the checker reads | 10 | 11 | 0 |
| `dropped_fact` / `changed_fact` / `added_fact` | 6 / 3 / 1 | 4 / 1 / 6 | 0 / 0 / 0 |
| `copied_input` | 2 | 0 | 0 |
| Dialect word found by the word list | 7 | 1 | 1 |

Missing-detail rule (T4), computed on the V3-R2 file: it asks on 33 of the 40 incomplete messages, for exactly the labelled details on 32, and needlessly on 1 of the 60 complete ones.

The exception: in the untuned model's rewrite of `t100` the word list found a dialect word that both raters accepted. If the team overrules the list on that row, the untuned model passes 83 instead of 82. No other row qualifies for such an overrule on the present ratings, so nothing else in the table can move.

These counts equal the ones the team recorded for V3-R1, row by row; when the script is given the V3-R1 metrics it scores once with no rating applied and stops if any of them moves, on the carried-over ratings and on the re-checked ones alike. With a scratch run record, the evaluator's own command line gave the same scores for the same inputs.

Two groups of statistics do depend on the label wording, and their V3-R2 values replace the V3-R1 ones: the automatic first look for each key-fact label in a rewrite, and whether a label is of a kind the checker reads.

| | Untuned | Tuned | Pipeline |
|---|---|---|---|
| Labels the first look does not find, V3-R1 labels | 86 | 82 | 68 |
| Labels the first look does not find, V3-R2 labels | 120 | 100 | 84 |
| Lost facts the checker reads / does not read, V3-R1 labels (carried-over marks) | 5 / 18 | 3 / 24 | 2 / 20 |
| Lost facts the checker reads / does not read, V3-R2 labels (carried-over marks) | 7 / 16 | 4 / 23 | 3 / 19 |

The V3-R2 labels are fuller phrases, so a literal match is rarer. Both groups are descriptive; neither is part of a pass count.

**The untuned baseline and its prompt.** The guidelines ask for an untuned model with a good prompt, so the baseline is not asked in the tuned model's format. It gets a one-line system prompt, the request written in every user turn, and four worked examples (`build_baseline_messages` in `src/prompts.py`). This format comes from the first training run of 25 November. Its first evaluation, on the historical golden test v2.2, gave the untuned model 23 automatic passes of 100. The team then compared four formats on 100 pairs of that run's validation file. In the first format, the instruction as system prompt with four worked examples, the untuned model returned 86 of the 100 messages unchanged and passed the automatic checks on 6. With the request in the user turn and three worked examples it passed on 82, against 54 without examples and 68 with an English system prompt. In that format the untuned model then passed 71 of 100 on v2.2, the baseline figure recorded for that run in `results/public_summary.json`. None of these figures is a result on V3-R2: they come from the first run's validation pairs and from v2.2. In particular, this 82 is not the untuned model's 82 automatic passes on V3-R2. The V3-R1 run kept the chosen system line and request and uses four travel-desk examples in place of the three earlier ones; the travel-desk examples were not put through the four-way comparison. `src/prompts.py` has not changed since 18:10 on 25 November, before the benchmark was merged (22:35) and before training started (22:58). The two overlap checks of section 6, run on its five worked examples on 30 November, find none of them in the golden test. The figures, the digests of the diagnostic files on the Hub and the limits are in [`review/baseline_prompt_choice.json`](../review/baseline_prompt_choice.json).

## 4. Human ratings on V3-R2 (carried over, provisional)

A rating key contains the key-fact labels, so every rating made under V3-R1 has a new key under V3-R2. The script maps all 206 rated rewrites one to one (8 keys are unchanged) and carries each rater's cells over unchanged. It fills no cell.

| System | Correct by both raters | Waiting only for a rater disagreement |
|---|---|---|
| Untuned + full prompt | 33 | 6 |
| Tuned alone | 41 | 9 |
| Tuned in the pipeline | 41 | 9 |

Untuned to tuned on these ratings: 21 wrong → right, 13 right → wrong, net +8, exact sign test p = 0.23. The pipeline released at least 38 rewrites in which both raters found the meaning changed. Details are in the [error analysis](ERROR_ANALYSIS_V3_R2.md). A second team member recomputed the three counts and the untuned-to-tuned change from the two sheets on 29 November and reports the same values; his computation is not in the repository.

Why these are provisional:

- **Labels.** 198 of the 206 rated rewrites belong to a row with a reworded label. In 63 of them a rater marked a fact whose label was reworded; in 17 a fact is marked and another label was reworded; in 118 no fact is marked. 8 rewrites have no reworded label. On each set's own re-check sheet the class of a row comes from that set's marks alone (set A: 57 / 18 / 123; set B: 47 / 13 / 138), so a sheet reveals nothing about the other set.
- **Open rows.** 16 verdicts and 37 lost-fact marks differ between the two sheets, on 51 rewrites. One more row needs a decision on a dialect word the word list flagged.
- **Sheets.** The ratings are the two sheets saved on 28 November, the second round described in [human evaluation](HUMAN_EVAL_V3_R1.md), which lists the workbooks with their SHA-256 digests. The team states that these are its own ratings and its own review and that they are the ratings of record. They show the V3-R1 label wording in all 206 rows, which is why the re-check below is still needed. The workbooks of both rounds, four in all, are in the team folder.

What makes them final, in this order:

1. Each rater set re-reads its own marks on the 198 rows under the V3-R2 wording, without seeing the other set's marks, and confirms or revises the lost-fact marks.
2. The raters of both sets settle the rows that are open after step 1 (`final`, `facts_lost_final`), and the word-list row the way the [annotation guidelines](annotation_guidelines.md) say: `yes` in `auto_dialect_wrong` if the word is fine in that sentence, or `dialect_left` in `final` if the raters missed it.
3. The settled sheet, already on V3-R2 keys, is scored:

```bash
python scripts/relink_v3_r2.py --predictions results/v3_r1 --r2-judgments results/v3_r2/judgments_v3_r2.csv \
    --r1-metrics results/v3_r1/metrics.json --out results/v3_r2
```

The aggregate reports the ratings as complete only when every rating cell is filled, both sets have re-checked every row with a reworded label, no disagreement is open and the scoring no longer reports a word-list conflict. Which rows need the re-check is taken from the two golden files, not from the sheet. The script refuses a sheet in which `final` or `facts_lost_final` is filled where the two sets agree, apart from the word-list case above: those cells settle a disagreement and do not replace an agreement. T1, T2 and T3 then get a final status; until then they are listed as `pending_human_judgments`.

## 5. Targets on V3-R2

The targets are those of [`review/v3_r1_targets.json`](../review/v3_r1_targets.json); the error analysis says when that record was written and committed.

| Target | Status on V3-R2 |
|---|---|
| T4, missing-detail questions | **Met, final**: 32/40 exact, 1/60 needless |
| T3, withholding | Limit of 15 withheld is met (10), final. Needless withholds: at most 2 on the carried-over ratings against a limit of 5 |
| T2, at most 3 released problems | Not met on the carried-over ratings: at least 38. Pending the re-check |
| T1, at least 10 more correct rewrites with p < 0.05 | Not met on the carried-over ratings: +8, p = 0.23. Pending the re-check and the open rows |

**T1 and T2 in plain terms.** Both are targets the team set for itself. The record says they were recovered unchanged from the team's plan and that T4, a rule check, had already been scored, so it is not a new preregistration; it was written and committed before the three systems were evaluated ([error analysis](ERROR_ANALYSIS_V3_R2.md), section 7) and has not changed since. Neither target is met, and the targets and the counts are reported as they stand.

*T1: does fine-tuning give more correct rewrites?*

- Target: at least 10 more correct rewrites from the tuned model than from the untuned one, on the same 100 messages, with an exact two-sided sign test below 0.05.
- Measured on V3-R2: 33 correct before, 41 after. 34 messages changed, 21 from wrong to right and 13 from right to wrong: a net of +8 with p = 0.23. With 34 changed messages, p < 0.05 needs at least 24 of them on one side.
- Verdict: not met. The tuned model is ahead, but on 100 messages a difference of this size cannot be told apart from chance.
- What the error counts show: fine-tuning removed leftover dialect words (13 → 3) and unchanged copies (2 → 0). Meaning changes, the most frequent error of both models, stayed where they were (48 → 47), and added facts became more frequent (1 → 6).
- What can still move it: correctness is open on 15 rewrites (6 of the untuned model, 9 of the tuned one), on the word-list decision for `t100` and on the verdict for `t096`, and the re-check under the V3-R2 wording can change lost-fact marks. Accepting all 15 gives +11 with p = 0.07, still short of the target; accepting only the tuned model's nine gives +17 (p = 0.006), and only the untuned model's six +2 (p = 0.86). T1 is reported as not met unless the settled ratings show otherwise.

*T2: are the rewrites the pipeline releases free of errors?*

- Target: at most 3 released rewrites with an error found by the raters.
- Measured on V3-R2: the pipeline released 90 rewrites, and in at least 38 of them (42%) both rater sets found the meaning changed.
- Verdict: not met, by a wide margin. The 38 rest on verdicts both sets agree on, so neither the open rows nor the re-check can bring the count near the limit; the next paragraph gives the count and its range.
- Why: the fact checker compares digits, dates, times, days, listed places, Latin tokens and supplied names. A rewrite can keep all of these and still say something else: two tickets became one, a question became a statement. On the settled rows the checker caught 7 of the 32 rewrites with a problem (22%), and the repair step produced no correct rewrite ([error analysis](ERROR_ANALYSIS_V3_R2.md), sections 3 and 4).
- What follows: the pipeline's checks do not make a released rewrite safe to send unread. What the pipeline does deliver is measured by the other two targets: it asks for the missing detail before rewriting (T4, met), and it withheld 10 rewrites, 7 of them rightly (T3).

**How the T2 figure is counted.** The rule is the evaluator's (`detail_problem` in `src/evaluate.py`): a released rewrite is a problem when the raters' verdict is `meaning_changed` or `content_added`, or when a key fact is lost. A leftover dialect word does not count here. Of the pipeline's 90 released rewrites on the carried-over ratings, 43 are settled and fine, 25 are settled problems (`released_problem` in the checker table) and 22 still have an open mark. In 13 of those 22 both rater sets wrote `meaning_changed` and only a lost-fact mark is disputed, so they are problems whatever the settlement: 25 + 13 = 38, which is every released rewrite on which both sets wrote `meaning_changed`. The other 9 are open: 6 with `dialect_left` against `ok`, 2 with `meaning_changed` against `ok`, and 1 with only a disputed lost-fact mark. On the carried-over marks the count therefore lies between 38 and 41, against a limit of 3: the 6 rows with `dialect_left` against `ok` have no lost fact marked and are not problems whichever of the two verdicts the adjudication keeps. The re-check under the V3-R2 labels concerns lost-fact marks and leaves the verdict cells alone, so it does not lower the 38; it can add problems by marking a lost fact. The list of the 47 rows and the tool that rebuilds it (`t2_cases.py`) are in the team's private bundle.

## 6. Training overlap against V3-R2

The overlap filters of `src/data_prep.py` compare each training pair with the `source` and `reference` of every golden row and with nothing else. Both fields are identical in V3-R2, so the result recorded for the training run (107 pairs removed, none left, [`review/v3_r1_preparation_summary.json`](../review/v3_r1_preparation_summary.json)) is the result against V3-R2 as well. On 29 November 2026 it was recomputed. The training files were rebuilt from the corpus and have the recorded SHA-256 digests; run against the V3-R2 file, the filter gives the same two files, with 107 pairs removed and none left; and a second check that shares no code with the filter found no overlap between the written rows and V3-R2 ([record](../review/v3_r2_training_overlap_recheck.json), `scripts/check_training_overlap.py`).

## 7. Public and private

Per-example files stay in the team's private bundle ([start instructions](START_TRAVEL_V3_R2.md), step 5): the prediction files, the rating sheets and the four rater workbooks as they stand in the team folder, `metrics.json`, `report.md`, the safety run log and the two sample rewrites of the adapter reload check, under `results/v3_r1/` and `results/v3_r2/`. Both folders are ignored by git. The public record is:

- [`results/public_v3_r2_summary.json`](../results/public_v3_r2_summary.json): the aggregate on V3-R2, without any text.
- [`review/v3_r2_linkage.json`](../review/v3_r2_linkage.json): the comparison of the two files, the digests, the key mapping and the state of the ratings.
- `scripts/relink_v3_r2.py` and `tests/test_relink_v3_r2.py`: the checks and the scoring. `python scripts/relink_v3_r2.py` runs the benchmark checks from any full clone; the scoring needs the private bundle.
