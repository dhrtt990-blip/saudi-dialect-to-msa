# Final submission checklist — 3 December 2026

**Evidence status — 3 December 2026.** PR #11 reports completed re-checks (198/198 per set) and zero open disputes. Its published aggregate is internally consistent, but the final private rating sheet, Mohammed's 104-row workbook, adjudication decisions, and the scoring log have not yet been received for independent reproduction. Treat the scores as team-reported adjudicated results pending this evidence check; do not present them as independently verified. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md) and [published scores](../results/v3_r2_final_scores.json).

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; Mohammed's 104 re-checks remain. Current disagreements: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).

Source: NLP Course Project: Final Submission Guidelines, two pages, and the instructor's Blackboard announcement supplied by the team leader. The official deadline is 14 December 2026 at 11:59 PM; one submission per team through Blackboard by the group leader. The detailed video table specifies 5–8 minutes, which satisfies the announcement's 5–10 minute window.

| Deliverable | Marks | Acceptance |
|---|---:|---|
| Report PDF | 25 | Ten required sections in order; all team members on first page; every reported number backed by notebook or script |
| Recorded video | 10 | 5–8 minutes; screen and voice; slides only for diagram and results; one unedited local demo with two normal requests and a failure |
| GitHub link | 3 | Latest commit before deadline; clean reproduction instructions, evidence and code |
| Hugging Face model link | 2 | Correct travel-v3-r1 adapter and model card; verify marker access |

## Report sections (required headings)

1. Problem statement (1): user, task, input and output, real example.
2. System design (5): diagram, trace one request, fine-tuned part.
3. Dataset (3): each source, size, licence, use, cleaning and training-format example.
4. Golden test (3): construction, reviewers, correctness and overlap checks; explain pre-training messages versus later label wording.
5. Models and fine-tuning (2): base parameter count, LoRA settings, training size, device, duration, Hub link.
6. Evaluation (4): metric rationale and comparison of untuned, tuned and full system on V3-R2.
7. Error analysis (3): false positives/negatives, two or three actual failures with reasons and adversarial outcomes.
8. Running locally (1): tested machine, format, size, measured per-request time.
9. Lessons learnt (2): strengths, limitations and proposed improvements.
10. Team and sources (1): contributions and disclosure of tools and outside code used and purposes.

## Remaining work and proposed internal deadlines

| Date (December 2026) | Owner | Evidence |
|---|---|---|
| 3–4 | Mohammed | Deliver the reported completed 104-row workbook, approved answers, final judgment file and run log for evidence verification |
| 4–5 | All raters | Verify settlement records, including t096 and t100, and the team's actual approval |
| 5–6 | Yasser | Replay the evaluation from the private final judgments and compare against PR #11 without changing targets |
| 3–5 | Mohammed | Measure local per-request latency, record hardware, model and method; check two normal requests and one failure |
| 3–9 | All, coordinated by leader | PDF with ten sections, actual examples, diagram, provenance, correct numbers |
| 8–10 | All | Record required video; check duration and playback |
| 10–12 | Leader and team | Verify clean clone, marker access to evidence and Hub, licence scope, member contributions and consistency |
| 13 | Leader | Submit the four items to Blackboard; retain receipt |

## Current evidence boundary

PR #11 reports both sets 198/198, with zero open disputes. Aggregate consistency checked; final row-level evidence and team settlement records remain required. Keep detailed outputs and workbooks private, with a suitable course-approved access arrangement for the marker. The team's chosen licence does not settle upstream permissions. Preserve frozen V3-R2 and the three prediction files. No retraining or score changes are required solely to meet the submission format.
