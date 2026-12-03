# Release candidate RC1 — 3 December 2026

Status: core artifacts consolidated and verified; **not submitted**. This candidate supersedes the Rev4 team package, not historical source, benchmark or scores. The actual PDF, editable source and slides are retained in the separate team package; [active manifest](../SUBMISSION_MANIFEST_V3_R2.json) identifies them by digest. The old submission manifest is historical V2.2.

## Integrated and verified

- PR #14 (full saved-prediction scoring replay), #15 (QA), #16 (historical latency verifier and separate follow-up protocol) are merged. Post-PR16 [CI](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47139219112) passed 301 tests, one private-evidence skip, zero failures. Frozen data and scoring code are unchanged.
- Final aggregate was reproduced byte-for-byte. Correct 33/44/44, automatic 82/88/89; T1/T2 not met; T3/T4 met. No open judgments. No new model inference or blind review.
- New verification command passed on the original timing CSV/JSON, all 12 rows; [verification](../review/v3_r2_latency_verification_2026-12-03.json). This is not the original measurement script and no new measurement was made.
- Six-page RC1 report, ten ordered headings, updated latency provenance; two Rev4 slides unchanged. All score values preserved. Team bundle includes recording guide, owner synchronization note and aggregate audit evidence; private individual files stay separate.

## Release owners and acceptance gates

Dates are proposed internal milestones, not instructor deadlines.

| Owner | Action still required | Evidence of completion | Internal date |
|---|---|---|---|
| Mohammed | Retrieve original benchmark_local.py, actual command, ask configuration and demo-missing input; if unavailable document honestly | Original source/digest and invocation or explicit unavailability | Dec 5 |
| Mohammed | Run local real-model demo and record two ordinary requests and one actual failure in one unedited take with voice | Actual raw MP4, model and commit identity | Dec 8 |
| Yasser | Read back Hub card, check evaluated travel-v3-r1 adapter digest, sync if required and confirm authorized marker access | Actual card commit, verified identity and access | Dec 6 |
| Yasser | Voice problem segment | 45-second original segment | Dec 8 |
| Musaad | Confirm contributions and review 12 safety interpretations; voice results | Individual confirmation, ~75-second segment | Dec 8 |
| Abdulrahman | Voice design and lessons, coordinate final video | 5–8 minute MP4, unedited demo section | Dec 10 |
| All members | Confirm names, actual section 10 contributions and safety interpretations | Written personal confirmations or explicit corrections | Dec 10 |
| Leader and Yasser | Clarify upstream licence and evidence/model access for marker; keep individual records private | Documented scope and authorized access | Dec 11 |
| Leader | Approve final report, video, GitHub and Hub links | Four accessible items, current manifest and digest check | Dec 12 |
| Leader | Submit once on Blackboard and retain receipt | Actual submission receipt | Dec 13 |

Official deadline 14 December 2026 at 11:59 PM. Report 25, video 10, code 3, model 2 marks allocated, not grades awarded. Only four deliverables required. Earlier rehearsal used synthetic narration and is not the final video. Model card inside GitHub matches scores; live Hub readback and marker access remain unverified. Do not merge old PR #1 or PR #5 wholesale: they contain earlier project states, already integrated evidence is identified in the current history. Preserve their provenance; no new training or score changes required.

No public individual judgments or predictions are included. This release candidate does not authorize broader publication or imply a completed submission.


**RC2 local evidence receipt (3 December):** The member-supplied benchmark source and invocation have been received and the 12-case order, digests and ask configuration checked. Independent archive provenance is pending. A mock smoke test passed; no real model rerun or Mac launch/video is asserted. Earlier missing-source statements are historical. See [RC2 local evidence](RC2_LOCAL_EVIDENCE.md).


**Current candidate: [RC2](FINAL_RELEASE_RC2.md).** The active manifest records the updated report and team bundle; the RC1 snapshot is preserved. Remaining member tasks and release gates are unchanged except the timing-source receipt described above.
