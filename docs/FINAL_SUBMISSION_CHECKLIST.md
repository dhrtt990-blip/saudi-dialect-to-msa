# Final submission checklist — 3 December 2026

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; At that historical checkpoint Mohammed's 104 re-checks remained. Disagreements then: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](../review/v3_r2_calibration_approval_2026-12-02.json).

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
| 3 Dec | Mohammed and leader | Completed: 18 evidence files received; 104 approved answers, final sheet and log checked |
| 3 Dec | Leader | Completed: 33 settlements and t096/t100 matched; technical explanations recorded separately; no verdict changes |
| 3 Dec | Leader | Completed: clean checkout, 297 tests passed (1 private-evidence skip), original scoring replay byte-identical to accepted aggregate |
| 3 Dec | Leader | Completed: PR #16 integrated, 301 tests passed, new verifier executed on original CSV/JSON successfully |
| 3 Dec | Leader | RC1 report and unchanged Rev4 two-slide deck consolidated; verify member confirmations and access |
| 8–10 | All | Record required video; check duration and playback |
| 10–12 | Leader and team | Confirm marker access to evidence and Hub, licence scope, member contributions and consistency; clean checkout already verified |
| 13 | Leader | Submit the four items to Blackboard; retain receipt |

## Current evidence boundary

Both sets 198/198, zero open disputes. Final judgments and settlement records checked; core results accepted. Raw timing records verified. Final team-voice recording and recovery of the original historical timing script remain outstanding; new verifier integrated and executed successfully. Keep detailed outputs and workbooks private, with a suitable course-approved access arrangement for the marker. The team's chosen licence does not settle upstream permissions. Preserve frozen V3-R2 and the three prediction files. No retraining or score changes are required solely to meet the submission format.

## Final QA gate — 3 December

See [final quality assurance](FINAL_QUALITY_ASSURANCE.md) and [active submission manifest](../SUBMISSION_MANIFEST_V3_R2.json). Report and slides are aligned with the reproduced aggregate. The earlier video is 403.36 seconds but has synthetic narration; the team-voice recording is not complete. The repository model card is aligned; direct Hub read was unavailable and marker access remains unverified. Do not describe the package as submitted.


**Local performance update (3 December):** historical CSV/JSON aggregates verified; a new offline verification and separate follow-up measurement tool is available. The original historical measurement script is still required for exact procedure provenance; no new real-model timing or completed team-voice recording is asserted. See [local performance and demo readiness](LOCAL_PERFORMANCE_AND_DEMO.md).

## Current release gate

Use [RC1 release status and owner list](FINAL_RELEASE_RC1.md) as the authoritative current checklist and [active manifest](../SUBMISSION_MANIFEST_V3_R2.json) for the candidate file digests. Earlier Rev4 references are historical. No final submission has been made.


**RC2 local evidence receipt (3 December):** The member-supplied benchmark source and invocation have been received and the 12-case order, digests and ask configuration checked. Independent archive provenance is pending. A mock smoke test passed; no real model rerun or Mac launch/video is asserted. Earlier missing-source statements are historical. See [RC2 local evidence](RC2_LOCAL_EVIDENCE.md).


**Current candidate: [RC2](FINAL_RELEASE_RC2.md).** The active manifest records the updated report and team bundle; the RC1 snapshot is preserved. Remaining member tasks and release gates are unchanged except the timing-source receipt described above.


**RC3 update (3 December):** supplied archive contents verified against prior digests; no contemporaneous script digest. The member's separate three-case AppTest log was reviewed; port 11439 was reported by the member, not recorded in the log. New configurable local launcher aligns preflight and application endpoint and model. No fresh full-benchmark inference or new timing, no completed video. Individual contributions are limited to confirmed roles; training and safety execution remain team-level pending clarification. See [current RC3 status](FINAL_RELEASE_RC3.md).
