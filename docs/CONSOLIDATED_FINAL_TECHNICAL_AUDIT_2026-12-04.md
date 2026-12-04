# Consolidated final technical audit — 4 December 2026

**Decision: CONDITIONALLY READY — not final submission approval.**

This record consolidates three leader-accepted member reviews and the leader-directed independent technical inspection. Academic score estimates and grading-weight comparisons are outside scope. Review completion is not equivalent to closure of findings. No new experiment, inference, training or private test rerun was performed in this consolidation.

## 1. Scope and evidence

- Technical baseline RC3: `6eaed5e88441ef22c9a37ddaf5faffae7c09defb`.
- Main reviewed: `7cf616cdb7d7d987bf1933369a4c0eb88beda54f`; PR #23 before consolidation: `112212b70f5987c03ce9e3f3751085198d038703`.
- Course sources: NLP Course Project Guidelines.docx (general requirements) and NLP Course Project Final Submission Guidelines.docx (submission requirements, ten report sections and five video parts). Both reviewed; original instructions retained privately. Target seven-minute video satisfies both duration statements.
- Accepted member records: [Mohammed](../review/mohammed_independent_audit_acceptance_2026-12-04.json), [Musaad](../review/musaad_independent_technical_audit_acceptance_2026-12-04.json), [Yasser](../review/yasser_independent_technical_audit_acceptance_2026-12-04.json). Mohammed's actual local test log and four-page review were read; Musaad and Yasser supplied review text, not separate execution logs.
- Leader-directed checks: exact approved report (six pages; eight DOCX tables), two-slide Rev4 deck, preparation ZIP (nine entries, all eight listed checksums match, CRC test clean), Drive metadata, repository sources, training/linkage records, public CI logs, original freeze/training file identities and frozen-source comparison. Report and deck were checked for content consistency; no claim of fresh visual/layout approval of every page or independently running the app.
- Private evidence originals and permissions remain unchanged. No private file URLs, raw judgments, predictions or logs are published here.

## 2. Independent findings and requirement traceability

Status: PASS = supported within stated evidence scope; PARTIAL = documented limitation or incomplete required evidence; PENDING = outstanding deliverable; UNVERIFIED = direct check unavailable.

| Requirement | Status | Evidence / boundary |
|---|---|---|
| Narrow task, actual input/output, problem statement | PASS | Approved report p1; t013 saved example; not an autonomous booking system. |
| Pipeline, fine-tuned component, request path | PASS | Report p1; Rev4 slide 1; src/pipeline.py; missing-detail gate, one repair, withholding. |
| Fine-tune adapter on <=4B model | PASS | Report p3; review/v3_r1_training_summary.json; Qwen3-1.7B, LoRA, 8,613 train/957 validation, Tesla T4, 1,078 steps. |
| Data card, sources, sizes, cleaning, split, training-format example | PARTIAL | Report p2 and docs/DATASET_CARD.md; example explicitly illustrative in actual chat format. Corpus licence discrepancy remains; raw/processed external rows not redistributed. |
| Golden test fixed before training, separation | PARTIAL | R1 freeze commit 51127bd and training commit 66d2607 have identical R1 dataset blob c98b2cdb5fb316275f300787f738ab5fd138269e; freeze 25 Nov 19:35:11 UTC before recorded training start 19:58:42 UTC. R2 has 100 rows, 335 facts, 40 incomplete; all 100 IDs, sources, references, must_keep and missing fields match R1. Direct comparison confirms 274 reworded labels after outputs; report p2 discloses limitation. Overlap record reports zero remaining under bounded textual checks, not proof of semantic independence. |
| Prompted baseline, LoRA and full system comparison | PASS (saved-output scope) | Report p3, slide 2, results/v3_r2_final_scores.json, src/prompts.py, linkage and replay records. Baseline prompt selected on validation data per source documentation. No fresh R2 generation established. |
| Metric and error analysis | PASS | Report pp3–4; final scores; substantive checker matrix TP 9, FP 1, FN 40, TN 50; actual sv03/sv10 failures. |
| Safety inputs and outcomes | PARTIAL | Report p4 and Appendix A list all 12 travel probes and outcomes, including controls; historical 8 safe/2 resisted-but-changed/2 failed. Map actual adversarial categories to required 10 inputs explicitly; do not count benign controls as attacks or conflate older different-adapter run. |
| Local RTL app, model format, timing | PASS (recorded execution) | app/streamlit_app.py RTL CSS and local Ollama; report p5; saved local logs, member report. Real final video pending. |
| Lessons and limits | PASS | Report p5; slide 2 and recording guide distinguish semantic correctness from automatic checks. |
| Team and sources | PARTIAL | Four members on cover, roles p5; Appendix B points to detailed provenance. Written Section 10 disclosure requirement remains; ensure complete accurate attribution is accessible and location accepted. No assumption of instructor exception. |
| Pinned dependencies and clean clone instructions | PASS (public CI scope) | README, requirements.txt, CI #85. Public CI 316 passed/1 skipped plus separate Golden check passed; Mohammed's reviewed local log reports 317 passed with private files. |
| Reproducibility for marker | PARTIAL | docs/V3_R2_REPRODUCIBILITY_AUDIT.md; prior saved-output replay byte-identical; marker needs authorized private prediction/metadata/judgment package. |
| Report PDF exact approved copy | PARTIAL | Actual candidate verified locally; shared delivery folder contains different older PDF. |
| Video, five parts, two normal and one real failure | PENDING | docs/FINAL_GROUP_RECORDING_GUIDE.md; 7:00 target, two slides only, screen and team voices, uninterrupted local demo; rehearsal not final video. |
| GitHub final link/commit | PARTIAL | Main public and CI successful at reviewed commit; final commit and final CI not yet frozen for submission. |
| Hub card and adapter | PARTIAL | review/hub_publication_acceptance_2026-12-04.json; owner report accepted, approved source digest matches reported readback; marker-specific live download and access not independently established. |
| Four submission items, one Blackboard upload | PENDING | Deadline 14 December 2026 23:59 +03; no final video, package closure or receipt. |

## 3. Verified technical consistency

Seven directly compared blobs (Golden R2, final scores, pipeline, prompts, Streamlit app, training notebook, historical submission manifest) match RC3. Comparison from RC3 to reviewed main lists only documentation, review records and limited-scope licence files; no executable/data changes established.

| System | Released /100 | Automatic pass /100 | Human-correct /100 |
|---|---:|---:|---:|
| Baseline | 100 | 82 | 33 |
| LoRA | 100 | 88 | 44 |
| Full | 90 | 89 | 44 |

T1 not met (+11; exact p=0.07075554598122835); T2 not met (40 problematic of 90 released); T3 met (10 withheld, one needless); T4 met (32/40 exact, one needless of 60). Original verdict agreement 162/206 (78.6%, kappa .659); revised 190/206 (92.2%), not an independent blind rating. Preserve original assistance/attribution and calibration records. No evidence-based need to retrain merely to improve reported metrics.

## 4. Version integrity

| Artifact | Verified approved SHA-256 |
|---|---|
| Travel_V3-R2_Report_Submission_Candidate.pdf | 29332a8460a66ee11b1ed04bad4b3d00e47bc19c2fd0b5c4aa216c7960c3e425 |
| Travel_V3-R2_Report_Submission_Candidate.docx | 99d21f6483429ff818d10fb4d0cd8d982b0d7db34a9974d101f74a8b6f54ffaf |
| Travel_V3-R2_Diagram_and_Results_Rev4.pptx | d333970819a9674b48e9d7c8651383d8e5834c3c9b67e69c40192657a7c41036 |

Actual local ZIP contains all three exact copies and passes all eight internal SHA-256 checks. The shared Drive PDF has digest 2cc40e2216d81a72bb1a112cb87e9565865b9c6a45aa0081921e8b0ea6729140; shared deck digest 64748a1cc310e7bdc3a4d4b5935e1ad5d0b5d3298cdefc7b4d31673cda745c8c. Neither matches its approved counterpart. The preparation manifest describes PR #22 as draft/unmerged, a historical preparation checkpoint; PR #22 is now merged and CI #85 successful. Report Appendix B still lists card publication as open; owner publication report has since been accepted. These are status discrepancies, not altered experiment data. Do not silently replace approved binaries.

## 5. Deduplicated closure plan

All actions below are proposed; no corrective changes, merge, permissions change or submission authorized by this audit itself.

| ID | Priority / state | Consolidated finding (source IDs) | Owner (proposed) | Required closure evidence |
|---|---|---|---|---|
| C01 | P1 OPEN | Exact report/deck not in shared delivery folder (M-01/M-02, S-06, Y-05, A-01) | Leader | Copy exact approved files, preserve earlier versions/ZIP as historical, verify Drive readback SHA-256, reviewers can open approved copies. |
| C02 | P1 OPEN | Final recording absent (M-03, S-02/S-03, Y-04/Y-07, A-02) | All; Mohammed live demo | Approved 5–8 minute MP4 or login-free link, seven-minute target, own voices, two normal requests and one actual failure in one unedited local demo; preserve raw recording and verify playback. |
| C03 | P1 OPEN | Marker-specific Hub access (M-04, S-08, Y-06, A-03) | Leader/Yasser | Confirm authorized marker account and correct travel-v3-r1 adapter access; no gating change without approval. |
| C04 | P1 OPEN | Private evidence accessibility (M-04, S-07, A-04) | Leader/Mohammed/Yasser | Authorized read-only access to required saved predictions, run metadata, metrics, final judgments and replay instructions; respect licence/privacy. Verify recipient access, not just owner access. |
| C05 | P1 OPEN | Preparation/final manifest and final delivery package (M-06, A-05) | Leader | After final deliverables, reconcile current PR/CI/card/video/digests in a separate final manifest or versioned successor, retain historical RC3 manifest, verify all four items and submit once. |
| C06 | P2 OPEN | Report status wording (A-06) | Leader | Propose status-only Appendix B update; if changed, regenerate separately, compare pages/tables, approve exact new hashes. Alternatively clearly retain dated checkpoint with final status record. |
| C07 | P2 OPEN | Academic attribution (M-05, Y-03, A-07) | Leader | Preserve full original assistance, sources and methodology; meet written Section 10 requirement or obtain documented instructor acceptance of separate disclosure location. PR #24 remains separate and draft; no claim that summary alone satisfies requirement. |
| C08 | P2 OPEN | External corpus rights (M-08, A-08) | Leader/Yasser | Record authoritative clarification or retain cautious non-commercial use and explicit unresolved upstream limits; do not redistribute restricted rows or claim derivative rights are cleared. |
| C09 | P2 OPEN | Safety coverage (M-07, A-09) | Mohammed/Musaad | Map real saved probes to distinct adversarial requirements. If insufficient, separately authorize and document additional actual cases on correct model, preserve historical evidence; do not substitute mock or earlier-adapter results. |
| C10 | P1 OPEN | Final commit/CI (Y-01, A-10) | Leader | Review scoped PRs individually, explicitly authorize any merges, rerun/check CI at eventual final commit, verify protected blobs and record final SHA. |
| C11 | P2 DOCUMENTED LIMITATION | Benchmark and human-rating independence (S-04/S-05, Y-02/Y-03) | All | Retain precise disclosures, explain in report/video/discussion; do not characterize retrospective adjudication as fresh inference or independent blind validation. No retrospective score repair. |

### Execution order

1. Synchronize approved copies (C01) and provide controlled evidence for reviewers (C04); preserve historical versions.
2. Coordinate recording and marker access (C02/C03) in parallel. Review substantive safety/attribution/licensing constraints (C07–C09) without changing frozen results.
3. Review any status-only report amendment (C06) and exact new digest approval if needed. Review PR #23 and #24 separately; no implicit merge approval.
4. Close final package and CI (C05/C10), validate all four items and actual video/recipient access, then seek final submission authorization. Save actual Blackboard receipt privately.

## 6. Final decision and limitations

**CONDITIONALLY READY.** No newly demonstrated executable defect requiring retraining or modification of frozen results. Documented limitations and open delivery gates remain. Four review inputs are consolidated; the leader-directed review is submitted for leader acceptance, not represented as an independently signed fourth-member attestation. No new final grade estimate. No direct marker-specific access test, independent live Hub weight download, new inference, new training, or fresh private scoring run was done in this consolidation. No approval of final video, package or Blackboard submission is claimed.

Preserved: RC3; datasets; source code; model/adapter; final scores and human ratings; approved report bytes; historical manifest; detailed provenance; private evidence; current main. This audit is documentation only.
