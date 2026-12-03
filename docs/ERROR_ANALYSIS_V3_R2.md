# Error analysis — V3-R2 golden test

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

Every number on this page is measured on the **V3-R2 golden test** (100 messages, 335 labelled key facts, 40 messages that lack a needed detail; SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76`). Its messages, references and protected facts are those of V3-R1, which was frozen in commit `51127bd` before the training run; V3-R2 rewords 274 of the 335 key-fact labels, and that was done after the outputs existed. [Evaluation on V3-R2](V3_R2_EVALUATION.md) gives the proof and the limits of this link.

The three systems were run once, on 26 November 2026, and their prediction files are unchanged (digests in [`results/public_v3_r2_summary.json`](../results/public_v3_r2_summary.json)). Two kinds of number follow:

- **Automatic counts are final for V3-R2.** They depend only on the rewrite and on the message, the reference, the protected facts and the missing-detail labels, all identical in V3-R2. One open decision can change one of them: overruling the word list on `t100` would raise the untuned model's passes from 82 to 83.
- **Human counts are carried over and provisional.** They come from the two rating sheets of 28 November 2026, given under the V3-R1 labels and carried to V3-R2 by key and fact number. They become V3-R2 ratings when the raters have re-checked the 198 rated rewrites whose labels were reworded and settled the open rows. A rewrite on which the two raters still differ counts as **not correct** until then, so the human counts are lower bounds.

The per-example report with the actual texts, three examples per error type taken in golden-test order and not picked by hand, is `results/v3_r2/report.md`. It is kept in the team's private bundle with the other per-example files.

## Evidence-checked adjudicated checker counts (3 December)

| Decision | No substantive problem | Substantive problem |
|---|---:|---:|
| Released | 50 (TN) | 40 (FN) |
| Withheld | 1 (FP) | 9 (TP) |

Withhold is the positive call. Precision is 9/10 = 90%; recall is 9/49 = 18.37%. A released rewrite with only residual dialect may fail overall correctness without being a substantive checker problem. These counts were recalculated from the private final judgments and saved per-example checks, not a new human review. The error examples, repair details and provisional breakdowns below describe the earlier 28 November checkpoint; do not mix its counts with this table. The final sheet has been inspected; the current checker counts were independently recalculated. Later sections are retained as historical analysis.

## 1. Automatic pass against human correctness — historical checkpoint

| System | Released | Passed the automatic checks | Correct by both raters (carried over) | Waiting only for a rater disagreement |
|---|---|---|---|---|
| Untuned model + full prompt | 100 | 82 | 33 | 6 |
| LoRA-tuned model alone | 100 | 88 | 41 | 9 |
| Tuned model in the pipeline | 90 | 89 | 41 | 9 |

Passing the automatic checks overstates quality: 37, 36 and 37 of the rewrites that passed them (untuned, tuned, pipeline) carry a problem both raters agree on. The automatic count is a ceiling, not a score.

## 2. Error types and counts — historical checkpoint

The output is a rewrite, not a yes-or-no decision, so the team defined its own error types. Counts are messages out of 100; one message can have several types.

| Error type | Found by | Untuned | Tuned | Pipeline |
|---|---|---|---|---|
| `dropped_fact` (a number, date, time, day, listed place or code is missing) | checker | 6 | 4 | 0 |
| `changed_fact` | checker | 3 | 1 | 0 |
| `added_fact` | checker | 1 | 6 | 0 |
| `name_lost` | checker | 0 | 0 | 0 |
| `copied_input` (message returned unchanged) | checker | 2 | 0 | 0 |
| `dialect_left` | word list and raters | 13 | 3 | 3 |
| `withheld` | pipeline | 0 | 0 | 10 |
| `meaning_changed` | both raters | 48 | 47 | 38 |
| `content_added` | both raters | 0 | 0 | 0 |
| `key_fact_lost` (a labelled key fact lost or changed) | both raters | 21 | 25 | 19 |
| `raters_disagree` (not settled) | raters | 23 | 27 | 22 |

Fine-tuning removed most dialect leftovers (13 → 3) and all unchanged copies (2 → 0). It did not reduce meaning changes (48 → 47) and it added facts more often (1 → 6).

Labelled key facts lost in released rewrites, as marked by both raters: 23 of 335 (untuned), 27 of 335 (tuned), 22 of 300 (pipeline). Of the pipeline's 22, only 3 are of a kind the checker reads under the V3-R2 labels; the other 19 are words such as a ticket count written as a dual, a place description or a condition. This split depends on the label wording. Lost facts of a kind the checker reads, under the V3-R2 labels: 7 of 23 (untuned), 4 of 27 (tuned), 3 of 22 (pipeline); under the V3-R1 labels they were 5, 3 and 2.

## 3. The fact checker as a yes-or-no decision — historical checkpoint

The pipeline makes one binary decision per message: release the rewrite or withhold it. Taking "withhold" as the positive call and the raters' reading of the same text as the truth:

| Pipeline decision | Meaning and key facts kept | Problem agreed by both raters, every mark settled | Not settled |
|---|---|---|---|
| Released (90) | 43 true negatives | **25 false negatives** | 22, of which 13 already have an agreed meaning change |
| Withheld (10) | **1 false positive** | 7 true positives | 2, of which 1 already has an agreed meaning change |

- **False negatives, 25:** released although both raters found the meaning changed or a key fact lost. In all 25 the raters agree on `meaning_changed`; in 15 of them a key fact is lost as well. Another 13 of the 22 unsettled releases already carry an agreed problem and wait only for a disputed fact mark, so at least 38 of the 90 released rewrites have an agreed problem.
- **False positive, 1:** `t086` was withheld because the month "7" was written as the month's name. The raters accept that rewrite.
- **True positives, 7:** rightly withheld. **Unsettled withholds, 2:** `t001`, `t051`. In `t051` both raters already agree that the meaning changed; only a fact mark is disputed.
- On the settled rows the checker catches 7 of 32 problem rewrites (recall 22%) and 7 of its 8 withholds are justified (precision 88%). Counting every rewrite with an agreed meaning change, settled or not, it withheld 8 and released 38: recall 8 of 46 (17%).

Why the checker misses so much: it compares digits, dates, times, days, listed places, Latin tokens and supplied names. A rewrite can keep every one of them and still say something else. Cases seen in the released rewrites (ids only; texts are in the report):

- `t046`, `t092`: two tickets became one ticket. The count is carried by the Arabic dual, not by a digit.
- `t002`: a hotel "closer to the Haram" because the booked one is "very far" became a hotel closer to "the mosque" that is at "a suitable distance".
- `t053`: both dates survive, but which is the current date and which is the wanted one is lost.
- `t010`: a question (full fare or a discount for a two-year-old?) became a statement that the child pays full fare.

## 4. The repair step

The pipeline asked the model for a repair 11 times. In 8 of the 11 the model returned the repair instruction itself instead of a rewrite (`t001`, `t026`, `t027`, `t045`, `t055`, `t064`, `t065`, `t072`). Seven of these were withheld. One, `t072`, passed the fact check because the instruction text contains the required number, and it was released as `OK_AFTER_REPAIR`; both raters marked it as a problem. The other three repairs (`t051`, `t054`, `t086`) still failed the check. The repair step produced no correct rewrite.

## 5. Examples that changed, in both directions

With about 100 examples a small gain can be chance, so the changes are counted both ways.

| From → to | Measured on | Wrong → right | Right → wrong | Stayed right | Stayed wrong |
|---|---|---|---|---|---|
| Untuned → tuned | correct by both raters | 21 | 13 | 20 | 46 |
| Untuned → tuned | automatic pass | 11 | 5 | 77 | 7 |
| Tuned → pipeline | correct by both raters | 0 | 0 | 41 | 59 |
| Tuned → pipeline | automatic pass | 1 | 0 | 88 | 11 |

- Untuned → tuned, human correctness: net +8, exact two-sided sign test p = 0.23. On the present judgments the gain cannot be told apart from chance.
- Wrong → right (21): t006, t008, t009, t013, t021, t022, t032, t040, t041, t052, t059, t069, t070, t073, t075, t078, t082, t085, t088, t095, t096.
- Right → wrong (13): t001, t002, t012, t017, t018, t020, t030, t056, t060, t063, t074, t091, t093. Four of them (t012, t017, t056, t060) are unsettled, not judged wrong.
- The open disagreements can still move this comparison: if every unsettled rewrite were settled as correct the net would be +11 (p = 0.07); settled only in the tuned model's favour +17 (p = 0.006); only against it +2 (p = 0.86). One more decision is open: on `t100` the word list flagged a dialect word in the untuned model's rewrite that both raters accepted. If the team overrules the list there, the untuned model has 34 correct rewrites and 83 automatic passes, and the first and third cases become +10 (p = 0.11) and +1 (p = 1.00).
- Tuned → pipeline: the pipeline adds no correct rewrite. Its one automatic gain is `t072`, the released repair instruction of section 4. What the pipeline does add is 7 justified withholds, at the cost of 1 needless one.

## 6. The system as deployed

With the missing-information check running first: 32 messages were asked for exactly the missing details, 1 was asked inexactly, 1 needlessly, 7 incomplete messages were not asked, 25 were rewritten correctly, 30 were rewritten and are not correct, and 4 were withheld. Handled as intended: 57 of 100.

## 7. Targets — historical checkpoint

The targets are those of [`review/v3_r1_targets.json`](../review/v3_r1_targets.json). That record carries the time 25 November 22:55 (UTC+3), three minutes before the training run started. Its first commit, `c2cd9fc` on the execution branch, is from 23:03, when training was already running and two and a half hours before the three systems were evaluated. It states that the targets were recovered unchanged from the team's earlier plan and that T4, which uses no model, had already been scored, so it is not a new preregistration.

| Target | Criterion | Outcome on the present judgments |
|---|---|---|
| T1 | at least 10 more human-correct rewrites, sign test p < 0.05 | Not met: +8, p = 0.23. Open, because the unsettled rows and the `t100` word-list decision can move it between +1 and +17. |
| T2 | at most 3 released rewrites with a problem | Not met: at least 38 have an agreed meaning change, 25 of them with every mark settled. No settlement of the open rows can change this. |
| T3 | at most 15 withheld, at most 5 withheld without need | Met: 10 withheld; 1 needless and 2 unsettled, one of which (`t051`) already has an agreed meaning change, so at most 2. |
| T4 | missing details asked exactly on at least 80%, needless asks at most 10% | Met: 32/40 and 1/60. |

What T1 and T2 mean, why they are not met and what can still change is set out in plain terms in [evaluation on V3-R2](V3_R2_EVALUATION.md#5-targets-on-v3-r2), section 5.

On V3-R2, T4 is final: the missing-detail rule reads only the message, and it gives the same 32/40 and 1/60 on the V3-R2 file. T1, T2 and T3 use the carried-over ratings. The aggregate file lists them as `pending_human_judgments` until the raters have re-checked the reworded rows and settled the open ones; the table states what the carried-over judgments already decide.

## 8. Limits of this analysis

- One run, 100 messages, one domain. The golden messages and part of the training templates were drafted the same way, so the test is easier than real customer traffic.
- 51 of the 206 rated rewrites still have an open disagreement (16 verdicts, 37 fact marks, 2 with both). The human counts will rise when they are settled, and T1 can change.
- The 28 November sheets were revised after the first comparison of 26 November was known. The figure to quote is the first round's 78.6% (kappa 0.659), not the 92.2% after revision. Set B began from AI-suggested labels, so neither is agreement between two independent human raters.
- The raters judged against the V3-R1 labels. V3-R2 rewords 274 labels without changing any source, reference or label position. Of the 206 rated rewrites, 198 belong to a row with a reworded label, and 63 carry a lost-fact mark on a label that was reworded. Until those are re-checked, the human counts are V3-R1 judgments read against V3-R2 labels.
- The prediction files are those of the V3-R1 run. They hold for V3-R2 because the systems read only the message and the protected facts, which are identical in both files; see [evaluation on V3-R2](V3_R2_EVALUATION.md).

## Rebuild

No model is needed. From a full clone, with the team's private bundle unpacked so that `results/v3_r1/` holds the prediction files and the rating sheet:

```bash
python scripts/relink_v3_r2.py --predictions results/v3_r1 --judgments results/v3_r1/judgments_2026-11-28.csv \
    --r1-metrics results/v3_r1/metrics.json --out results/v3_r2
```

The script first checks that V3-R2 differs from V3-R1 only in label wording and that the prediction files carry their recorded digests, then scores them on V3-R2 with the evaluator's own functions. It stops if a score that does not depend on label wording differs from the V3-R1 result. Without the private bundle, `python scripts/relink_v3_r2.py` runs the benchmark checks alone.
