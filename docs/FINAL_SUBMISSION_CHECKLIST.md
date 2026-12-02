# Final submission checklist — 2 December 2026

**Revised checkpoint — 2 December 2026.** The team leader confirmed the revised five fact-loss marks on behalf of the assigned reviewer (Musaad's 94-row allocation). The earlier human review remains recorded; the five revisions are technical suggestions accepted by the leader, not a new personal review by Musaad or a new independent blind assessment. The original team apply tool accepted all 94 cells, changed exactly five fact-loss marks and preserved the other 201 rated outputs and all set B judgments. Set A 94/198, set B 198/198; 104 Mohammed re-checks remain. Current open counts: 16 verdict disagreements, 27 fact-mark disagreements, no overlap (43 distinct outputs), plus t100 and exact-output confirmation t096. No final adjudication or system scoring has been performed. See [revised approval record](../review/v3_r2_a94_leader_confirmation_2026-12-02.json).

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
| 2–4 | Mohammed | 104 remaining set A key-fact re-checks; confirm prior zero marks and exact t096 output |
| 4–5 | All raters | Regenerate adjudication after all re-checks; resolve open rows and t100 |
| 5–6 | Yasser | Apply final decisions and rebuild metrics with relink; retain original targets, confirm aggregate matches |
| 3–5 | Mohammed | Measure local per-request latency, record hardware, model and method; check two normal requests and one failure |
| 3–9 | All, coordinated by leader | PDF with ten sections, actual examples, diagram, provenance, correct numbers |
| 8–10 | All | Record required video; check duration and playback |
| 10–12 | Leader and team | Verify clean clone, marker access to evidence and Hub, licence scope, member contributions and consistency |
| 13 | Leader | Submit the four items to Blackboard; retain receipt |

## Current evidence boundary

Set B 198/198; set A 94/198 according to the recorded approval and successful apply run. No final human scores claimed. Keep detailed outputs and workbooks private, with a suitable course-approved access arrangement for the marker. The team's chosen licence does not settle upstream permissions. Preserve frozen V3-R2 and the three prediction files. No retraining or score changes are required solely to meet the submission format.
