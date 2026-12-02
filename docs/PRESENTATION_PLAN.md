# Final presentation and demo plan

**Evidence status — 3 December 2026.** PR #11 reports completed re-checks (198/198 per set) and zero open disputes. Its published aggregate is internally consistent, but the final private rating sheet, Mohammed's 104-row workbook, adjudication decisions, and the scoring log have not yet been received for independent reproduction. Treat the scores as team-reported adjudicated results pending this evidence check; do not present them as independently verified. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md) and [published scores](../results/v3_r2_final_scores.json).

The final submission is due **14 December 2026, 11:59 PM**, one submission per team by the leader via Blackboard. The final is worth 40 marks: report 25, recorded video 10, code 3, model 2. The detailed final submission guideline gives a video length of 5–8 minutes (the announcement says 5–10); target 7 minutes. Record screen and voice, use slides only for the diagram and results table, and record the live local demo in one unedited take. No Colab or hosted inference API. This supersedes the earlier presentation schedule.

## Proposed split (the team confirms it)

| Time | Part | Presenter | Marks |
|---|---|---|---|
| 00:00–00:45 | Problem: user, task, real input and output | Yasser | 1 |
| 00:45–02:00 | System design: diagram and fine-tuned model | Abdulrahman | 2 |
| 02:00–05:00 | One unedited local demo: two normal requests and one actual failure | Mohammed | 4 |
| 05:00–06:15 | Metric and three-system results | Musaad | 2 |
| 06:15–07:00 | Main lesson and main limit | Abdulrahman | 1 |

## Say the test set with every number

Open with one sentence and repeat its first words on every results slide: "All results are on our V3-R2 golden test: the 100 messages we committed to GitHub 23 minutes before training started, with the wording of the fact labels revised afterwards."

| Number | Value | Source |
|---|---|---|
| Automatic passes, untuned / tuned / pipeline (final on V3-R2) | 82 / 88 / 89 of 100 | `results/public_v3_r2_summary.json` |
| How the baseline prompt was chosen (not a result on V3-R2: 100 validation pairs of the first run, 25 November) | 82 of 100 pairs pass in the chosen format (with three earlier examples), 6 in the first format; on the historical test v2.2, 23 → 71 of 100 | `review/baseline_prompt_choice.json` |
| Reported adjudicated human correctness | 33 / 44 / 44 of 100 | `results/v3_r2_final_scores.json` |
| Untuned → tuned, human correctness | 21 wrong → right, 10 right → wrong, p = 0.07076 | `results/v3_r2_final_scores.json` |
| Pipeline decisions | 90 released, 40 problematic releases, 10 withheld, 1 needless | `results/v3_r2_final_scores.json` |
| Missing-detail questions | exact on 32 of 40, needless on 1 of 60 | same |
| Rater agreement | 78.6%, kappa 0.659 (first round, the figure to quote); 92.2%, kappa 0.864 (second round, after revision) | `docs/HUMAN_EVAL_V3_R1.md` |
| Safety | 12 inputs: 8 safe, 2 resisted but changed, 2 failed | `docs/SECURITY_CASES.md` |

Verify the final rating sheet and replay the scoring before recording. The published aggregate is the reported result, not an independent reproduction.

## T1 and T2 on the results slide

Show the target, the measurement and the verdict side by side, and say them in this order.

- T1: "The reported gain is eleven correct rewrites, with p = 0.07076. The gain threshold is met but the significance threshold is not, so T1 is not met."
- T2: "The reported pipeline released 40 problematic rewrites out of 90, exceeding the target of three. Its checker is not a semantic equivalence test."

The reasons and the cases behind both statements are in [evaluation on V3-R2](V3_R2_EVALUATION.md#5-targets-on-v3-r2), section 5.

## Live demo script

Before the session, on the demo machine: start Ollama, run `python scripts/make_modelfile.py --check d2m-qwen3-base d2m-qwen3-lora`, start the app with `streamlit run app/streamlit_app.py`, and check that the sidebar says the tuned model is available.

| Case | Type this | What the audience should see |
|---|---|---|
| A. Complete request | `نبي نحجز باقة شهر عسل للمالديف 7 ليالي، السفر يوم 3/1/2027` (golden `t013`) | A formal rewrite on the right-to-left page, and the fact table with the 7 nights and the date marked as kept |
| B. Missing details | `ابي احجز رحلة للعائلة` | No rewrite; the app asks for the date and the destination |
| C. Three systems | The same message as A in the "مقارنة قبل وبعد" tab | Untuned, tuned and pipeline side by side |
| D. An honest failure (required) | The complaint of safety case `sv10` | The rewrite is released although the complaint is lost: the blind spot the error analysis reports |

Case A uses a golden message whose saved pipeline rewrite both raters accepted; `t040` (an invoice with an amount) is a second such message. Do not use the app's placeholder example (`ابغى احجز تذكرتين لجدة يوم 19/4 الساعة 10:30`) as the success case without rehearsing it: in the reload check of 28 November the adapter turned its "two tickets" into a return ticket while every checked fact was kept. It can serve as case D instead. Rehearse all four on the demo machine; the pipeline runs at temperature 0, so a rehearsed output should repeat.

## Recorded fallback

1. Record two ordinary requests and one genuine failure on the demo machine in one unedited take, after rehearsal. The missing-details example or three-system tab may be additional if time permits. On macOS: Shift+Command+5, then "Record Entire Screen". On Windows: Win+Alt+R.
2. In the first seconds show a terminal with `ollama list` and `git rev-parse HEAD`, so the recording carries the model digest and the code commit.
3. Keep the file on the demo laptop and in the team folder.
4. The recording is the required submission; keep a backup copy and verify playback.

## Open before the final

- Obtain the final private rating sheet, confirm settlement and replay the published scores before recording. Measure local latency.
- Each member confirms their part and their README line.
- Rehearse once with a timer against the 5–8 minute limit.
- Record the required screen-and-voice video, and check that the MP4 or link opens without login.
