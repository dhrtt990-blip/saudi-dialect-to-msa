# Final presentation and demo plan

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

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

The final rating sheet and complete original scoring replay have been checked; the aggregate is byte-identical. No fresh inference is claimed.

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

- Final private evidence and raw latency checked. Original scoring replay passed; benchmark script integration remains separate. Record the actual team-voice demo when the leader resumes that task.
- Each member confirms their part and their README line.
- Rehearse once with a timer against the 5–8 minute limit.
- Record the required screen-and-voice video, and check that the MP4 or link opens without login.

## Historical QA checkpoint — 3 December

The two-slide Rev4 deck matches the final aggregate. The existing narrated rehearsal is 403.36 seconds (within the specified duration), but it uses synthetic narration and is not the required team-voice recording. Keep the live demonstration in one unedited take with actual observed outputs. See [final QA](FINAL_QUALITY_ASSURANCE.md).


**Local performance update (3 December):** historical CSV/JSON aggregates verified; a new offline verification and separate follow-up measurement tool is available. The original historical measurement script is still required for exact procedure provenance; no new real-model timing or completed team-voice recording is asserted. See [local performance and demo readiness](LOCAL_PERFORMANCE_AND_DEMO.md).


**RC1 consolidation — 3 December 2026:** earlier Rev4/deferred integration statements are historical. PR #16 is merged and its post-merge CI passed (301 passed, 1 private-evidence skip). The new historical-log verifier was run against the actual 12-request CSV/JSON with success. The original measurement script has not been located, and no new real-model timing was performed. The updated RC1 report includes this distinction; Rev4 slides are unchanged. See [release status](FINAL_RELEASE_RC1.md) and [active manifest](../SUBMISSION_MANIFEST_V3_R2.json).


**RC2 local evidence receipt (3 December):** The member-supplied benchmark source and invocation have been received and the 12-case order, digests and ask configuration checked. Independent archive provenance is pending. A mock smoke test passed; no real model rerun or Mac launch/video is asserted. Earlier missing-source statements are historical. See [RC2 local evidence](RC2_LOCAL_EVIDENCE.md).


**RC3 update (3 December):** supplied archive contents verified against prior digests; no contemporaneous script digest. The member's separate three-case AppTest log was reviewed; port 11439 was reported by the member, not recorded in the log. New configurable local launcher aligns preflight and application endpoint and model. No fresh full-benchmark inference or new timing, no completed video. Individual contributions are limited to confirmed roles; training and safety execution remain team-level pending clarification. See [current RC3 status](FINAL_RELEASE_RC3.md).

## Current group recording instructions — supersedes old launch examples

The team plans to meet on 7 or 8 December 2026 (exact date/time pending). Use the frozen verified technical snapshot and actual local endpoint; earlier RC3 and Rev4 references above are historical. From the repository root run `bash scripts/start_demo.sh "$PWD" http://127.0.0.1:11439` on the demo Mac. Confirm actual Ollama endpoint and digest, not the historical root adapter. Show `git rev-parse HEAD` and model identity. The two normal cases are t013 and t040; the third must be an actually observed failure (rehearse sv10). Do not promise deterministic repetition or fabricate an output. Record screen and English narration simultaneously for the entire demo, no internal cuts or post-dub. Use only the approved two-slide Rev6 deck for diagram/results; verify it in the actual playback software. Rev6 contains the current diagram, target thresholds, primary metric and denominator labels. Use real saved input/output in a plain text editor for the problem segment, and a non-slide screen for lessons. Target seven minutes. The final MP4 must play and be within 5–8 minutes; if submitted as a link, grant viewer access to the video file only and verify anonymous playback in a signed-out browser. At final submission verify the GitHub main SHA and CI and provide both the Hub repository and the evaluated adapter path (https://huggingface.co/saudi-dialect/d2m-qwen3-1.7b-lora/tree/main/travel-v3-r1); the root adapter is historical. Restricted C04 evidence and marker-specific access remain separate.
