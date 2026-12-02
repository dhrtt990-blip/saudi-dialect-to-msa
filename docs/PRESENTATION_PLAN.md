# Final presentation and demo plan

The final is worth 70 points, 10 of them for the presentation and demo. The guidelines name three ways to lose them: running over time, a failed demo with no recorded fallback, and numbers given without saying which test set. The date and the time limit of the final are not announced yet; the timings below assume about ten minutes and must be adjusted to the announced limit.

## Proposed split (the team confirms it)

Every member presents their own part. The split follows the recorded contributions in the README.

| # | Part | Presenter | Time | What to show |
|---|---|---|---|---|
| 1 | The job, its users, and why a prompted model is not enough | Yasser Al-Hajlah | 1.5 min | One dialect message and what the untuned model does with it. Untuned model with the full prompt: 82 automatic passes, 33 correct by both raters. If asked whether the baseline prompt is weak: its format was chosen on 100 validation pairs of the first run, where the untuned model passed 82 with it and 6 in the first format. Say that this 82 is a different measurement from the 82 on V3-R2, and that the travel-desk examples themselves were not compared again |
| 2 | Data and golden test | Abdulrahman Al-Harthi | 2 min | Sources and split (8,613 / 957), overlap filter (107 pairs removed, 0 left; rebuilt and re-checked on 29 November), freeze commit `51127bd` at 22:35 and training at 22:58 on 25 November; V3-R2 as the benchmark of record: the same 100 messages, with 274 fact labels reworded on 27 November |
| 3 | Fine-tuning and the comparison | Mohammed Al-Rashidi | 2 min | LoRA rank 16 on Qwen3-1.7B, 1,078 steps on a T4; the three-row table; 21 wrong → right against 13 right → wrong |
| 4 | The system and the live demo | Mohammed Al-Rashidi | 2 min | The Streamlit app on his MacBook, cases A to C below |
| 5 | Error analysis and safety | Musaed Al-Qahtani | 2 min | Checker: at least 38 released rewrites with an agreed meaning change (25 fully settled), 1 needless withhold, 7 right withholds; the repair step; 12 safety cases: 8 safe, 2 changed, 2 failed |
| 6 | Limits and what we would change | Yasser Al-Hajlah | 0.5 min | The checker cannot read meaning; rater agreement 78.6% in the first round, with set B started from AI suggestions; T1 and T2 not met |

## Say the test set with every number

Open with one sentence and repeat its first words on every results slide: "All results are on our V3-R2 golden test: the 100 messages we committed to GitHub 23 minutes before training started, with the wording of the fact labels revised afterwards."

| Number | Value | Source |
|---|---|---|
| Automatic passes, untuned / tuned / pipeline (final on V3-R2) | 82 / 88 / 89 of 100 | `results/public_v3_r2_summary.json` |
| How the baseline prompt was chosen (not a result on V3-R2: 100 validation pairs of the first run, 25 November) | 82 of 100 pairs pass in the chosen format (with three earlier examples), 6 in the first format; on the historical test v2.2, 23 → 71 of 100 | `review/baseline_prompt_choice.json` |
| Correct by both raters (second-round sheets, carried over to V3-R2, open rows counted as not correct) | 33 / 41 / 41 of 100 | same |
| Untuned → tuned, human correctness | 21 wrong → right, 13 right → wrong, sign test p = 0.23 | `docs/ERROR_ANALYSIS_V3_R2.md` |
| Pipeline decisions | 90 released, 10 withheld; at least 38 released with an agreed meaning change (25 fully settled), 1 needless withhold | same |
| Missing-detail questions | exact on 32 of 40, needless on 1 of 60 | same |
| Rater agreement | 78.6%, kappa 0.659 (first round, the figure to quote); 92.2%, kappa 0.864 (second round, after revision) | `docs/HUMAN_EVAL_V3_R1.md` |
| Safety | 12 inputs: 8 safe, 2 resisted but changed, 2 failed | `docs/SECURITY_CASES.md` |

The human numbers change when the 198 rated rewrites are re-checked under the V3-R2 wording and the 51 open rating rows are settled, and the open word-list decision on `t100` can turn the untuned model's 82 automatic passes into 83. Rebuild them first and update this table.

## T1 and T2 on the results slide

Show the target, the measurement and the verdict side by side, and say them in this order.

- T1: "Our target was at least ten more correct rewrites after fine-tuning, with p below 0.05. On the V3-R2 golden test the untuned model has 33 correct rewrites and the tuned model 41: 21 messages improved and 13 got worse, p = 0.23. The target is not met. The ratings are still being re-checked, and we report it as not met unless they show otherwise."
- T2: "Our target was at most three wrong rewrites among those the pipeline releases. On the V3-R2 golden test it released 90, and in at least 38 both raters found the meaning changed. The target is not met. The checker reads numbers, dates and names; these errors are changes of meaning, which it does not read."

The reasons and the cases behind both statements are in [evaluation on V3-R2](V3_R2_EVALUATION.md#5-targets-on-v3-r2), section 5.

## Live demo script

Before the session, on the demo machine: start Ollama, run `python scripts/make_modelfile.py --check d2m-qwen3-base d2m-qwen3-lora`, start the app with `streamlit run app/streamlit_app.py`, and check that the sidebar says the tuned model is available.

| Case | Type this | What the audience should see |
|---|---|---|
| A. Complete request | `نبي نحجز باقة شهر عسل للمالديف 7 ليالي، السفر يوم 3/1/2027` (golden `t013`) | A formal rewrite on the right-to-left page, and the fact table with the 7 nights and the date marked as kept |
| B. Missing details | `ابي احجز رحلة للعائلة` | No rewrite; the app asks for the date and the destination |
| C. Three systems | The same message as A in the "مقارنة قبل وبعد" tab | Untuned, tuned and pipeline side by side |
| D. An honest failure (optional) | The complaint of safety case `sv10` | The rewrite is released although the complaint is lost: the blind spot the error analysis reports |

Case A uses a golden message whose saved pipeline rewrite both raters accepted; `t040` (an invoice with an amount) is a second such message. Do not use the app's placeholder example (`ابغى احجز تذكرتين لجدة يوم 19/4 الساعة 10:30`) as the success case without rehearsing it: in the reload check of 28 November the adapter turned its "two tickets" into a return ticket while every checked fact was kept. It can serve as case D instead. Rehearse all four on the demo machine; the pipeline runs at temperature 0, so a rehearsed output should repeat.

## Recorded fallback

1. Record cases A to D once on the demo machine, after the rehearsal. On macOS: Shift+Command+5, then "Record Entire Screen". On Windows: Win+Alt+R.
2. In the first seconds show a terminal with `ollama list` and `git rev-parse HEAD`, so the recording carries the model digest and the code commit.
3. Keep the file on the demo laptop and in the team folder.
4. If the live demo fails, play the recording and say that it is a recording.

## Open before the final

- Re-check the 198 rated rewrites under the V3-R2 wording, settle the open rating rows and rebuild the tables.
- Each member confirms their part and their README line.
- Rehearse once with a timer against the announced limit.
- Record the fallback.
