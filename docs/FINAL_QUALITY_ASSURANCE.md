# Final Quality Assurance — 3 December 2026

Scope: the supplied NLP Course Project Final Submission Guidelines, Rev3 report and slides, final scores, private raw timing evidence, and the merged repository model card. PR #14 was merged in `3bc2151b4e58dcad145140f2baa00595272daea1`; [post-merge CI](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/actions/runs/47135429051) succeeded. Frozen data, evaluation code and score blobs were unchanged.

## Report and presentation

The revised report (Rev4, six pages) has all ten headings in the guideline's order, all four names on page one, a diagram with an actual saved example, dataset source sizes/terms, benchmark construction and leakage checks, training settings, metric rationale, three-system table, two real failure examples, checker confusion matrix, 12 recorded robustness cases, hardware/model/timing, lessons and contributions/tool disclosure. The slide deck has exactly two slides (diagram and results). The report and slide tables were compared programmatically with the final score JSON and visually reviewed after PDF rendering. Revised wording records the original evaluator's byte-identical replay rather than a pending replay. No numerical values were changed.

| System | Released | Automatic | Correct |
|---|---:|---:|---:|
| Baseline | 100 | 82 | 33 |
| Fine-tuned | 100 | 88 | 44 |
| Full pipeline | 90 | 89 | 44 |

T1/T2 not met; T3/T4 met. Exact paired p = 0.07075554598122835. All three compared final aggregate files SHA-256 `ef238e553ddf0d2ce900a537dd15e2ac4b284ff714b684a787a8f6117cfc0929`. No new inference or independent blind rating. See [replay](V3_R2_REPRODUCIBILITY_AUDIT.md). Raw timing CSV and JSON agree on 12 requests, mean 1.458397 s and median 0.940860 s. The benchmark script remains deferred, which is a gap against the requirement that every number come from a repository notebook or script. Individual contribution and safety interpretation confirmations remain outstanding.

## Submission gates

| Item | Marks allocated | Status |
|---|---:|---|
| PDF report | 25 | Content/layout checked; contribution and script evidence confirmations outstanding |
| Video | 10 | Earlier rehearsal duration 403.360677 s; synthetic narration. Final team-voice screen recording and local unedited demo pending |
| GitHub | 3 | Clean checkout and original evaluator replay passed; PR #14 merged; current manifest identifies active V3-R2 |
| Hub | 2 | Repository model card matches the accepted numbers and evaluated travel-v3-r1 adapter. Direct live Hub card/02bb087 read unavailable during QA; owner verification, synchronization if necessary and marker access pending |

The mark allocations are not awarded grades. Target video duration 5–8 minutes satisfies the detailed guideline; local demo must include two normal requests and one actual failure. No private rating sheet, individual predictions or corpus rows are published. Upstream licence scope and marker evidence access remain open. Submit once via Blackboard by team leader before 14 December 2026 11:59 PM. No submission or final video was performed in QA.

The Rev4 package is retained separately by the team; see [active manifest](../SUBMISSION_MANIFEST_V3_R2.json) for exact file digests. The original `SUBMISSION_MANIFEST.json` is a historical V2.2 snapshot.


**Local performance update (3 December):** historical CSV/JSON aggregates verified; a new offline verification and separate follow-up measurement tool is available. The original historical measurement script is still required for exact procedure provenance; no new real-model timing or completed team-voice recording is asserted. See [local performance and demo readiness](LOCAL_PERFORMANCE_AND_DEMO.md).


**RC1 consolidation — 3 December 2026:** earlier Rev4/deferred integration statements are historical. PR #16 is merged and its post-merge CI passed (301 passed, 1 private-evidence skip). The new historical-log verifier was run against the actual 12-request CSV/JSON with success. The original measurement script has not been located, and no new real-model timing was performed. The updated RC1 report includes this distinction; Rev4 slides are unchanged. See [release status](FINAL_RELEASE_RC1.md) and [active manifest](../SUBMISSION_MANIFEST_V3_R2.json).
