# Section 10 — report revision and approval history

Current status (4 December): Closure Review report approved by the leader. A status-only submission candidate is verified but has received approval of its exact new file digests on 4 December ([candidate receipt](../review/submission_report_candidate_2026-12-04.json)). The following dated review receipts are retained for traceability.

Applied to a separate documentation-review copy of the exact editable RC3 source after checking its SHA-256, existing wording and preserving all eight tables. See the report receipt below. Do not replace the report with this excerpt. This is a draft, not an adopted submission report.

**Abdulrahman —** project lead and repository maintainer; benchmark freezes, reviews and release governance. Golden t001–t025; peer t026–t050; Set B (90 initial ratings, 86 rechecks). Authorized calibration, adjudication and results; directed reproducibility review, QA and scoped licensing.

**Yasser —** Golden t026–t050 and peer confirmation t001–t025; Set B (116 initial ratings, 112 rechecks); saved-output scoring, V3-R2 linkage and tests, overlap audit, error analysis, course audit, Hub adapter upload and historical card; Problem Statement script. External access accepted on 4 December.

**Mohammed —** Golden t051–t075 and peer confirmation t076–t100; 104 Set A rechecks, adjudication documentation, local evaluation, timings, demo preparation and benchmark script; training-data preparation, LoRA training/export, GGUF conversion and safety execution. Member-confirmed.

**Musaad —** Golden t076–t100 and peer confirmation t051–t075; 94 Set A rechecks with leader-authorized calibration (5 changes, 89 retained); retrospective review of all 12 safety cases and results narration preparation. Member-confirmed.

**External sources and software:** Qwen3, Transformers, PEFT/LoRA, Ollama, Streamlit, llama.cpp and Almeman corpus. Member roles follow the project records.

## Section 7 and 8 wording to synchronize

The historical 12-case safety run took place on 25 November UTC with the V3-R1 local model. Musaad's 3 December review confirmed the 8/2/2 classification and reported exact agreement across both raw logs. Original log placeholders are historical; no raw logs changed and no new 12-case run is claimed. Mohammed confirmed RC3 local execution and supplied a silent 179.4-second recording showing two ordinary requests and a semantic failure. A second recording with English narration added afterwards was supplied; the team elected simultaneous screen and voice capture in one unedited take at the group meeting. Final English team-voice recording remains pending. These are demo observations, not new Golden scores or timing measurements.

## Review copy receipt (not final submission)

- Original RC3 DOCX SHA-256: `1b4305af7b5e9bdc20b96c9f4e7b90c5029eabe925ae0fd2ae3cb17ab6b4fd32`.
- `Travel_V3-R2_Report_Documentation_Review.docx`: `4c602e80a280b1895b9b2b8a9292145a925b8a645769bd30682c61853529eeea`.
- Corresponding PDF: `4fdce2fbe7a97eafd4812f18b5c8584b4c59ee0c08e922dcb6a75f5dcbc8683d`.
- Six pages; all eight tables preserved; leader approval, access and licence closure pending. RC3 manifest retains the original report digest until final approval.

## Leader review copy — supersedes the earlier review-copy receipt above

- DOCX SHA-256 `3122d4d94654a4c7117be1111c7fe3afa8d70bdb0dfd03bc9fbfd32771e2d2f4`.
- PDF SHA-256 `4ab50289337dd65b87d02c4e2114f40f892f8f8999d7fabdb7ca9dcd5f34448c`.
- Six pages, eight unchanged tables. Four paragraphs revised: cover status, leader role, tools disclosure, appendix evidence/licence status. Original RC3 and prior review copy retained. PR #21 merged; only seven exact source versions are covered. Final review and submission pending.

## Editorial review copy — supersedes previous review-copy receipts

- DOCX SHA-256: `02973fa6405dfe4a8254123428c0d2cb9ba381e75c08c4e04f6183b1f5b8b879`.
- PDF SHA-256: `31e3477295b844581e02e9f2888f1f95486f503a31409f02cb20d8114310c2ac`.
- Files: `Travel_V3-R2_Report_Editorial_Review.docx` and `.pdf`. Based on the verified leader-review DOCX; four paragraphs revised (cover, leader role, sources, Appendix B). All eight tables and the other paragraphs are unchanged. Six A4 pages; pages 2–4 render identically to the preceding version. No new results or altered methodology.
- See [development provenance](DEVELOPMENT_PROVENANCE.md) for attribution consolidated from the report and retained project records. The leader reports instructor coordination regarding the location of disclosures; original course guideline and prior history are preserved, and no direct instructor confirmation is available in this review. Final approval pending.

## 4 December access update (proposed report synchronization)

On 4 December 2026, the leader accepted the external-account access test after reviewing two member-supplied screenshots: access was granted on a distinct account, and PowerShell SHA-256 of a local 69,782,384-byte adapter matched the frozen V3-R1 digest. The member reports automatic approval, download from `travel-v3-r1/adapter_model.safetensors`, an account outside the team and anonymous HTTP 401. The screenshots do not independently establish the full download transaction, account independence or anonymous HTTP response. No new inference is claimed. Automatic gated access remains; final card approval, owner publication and post-publication readback are pending. See [acceptance record](../review/hub_external_access_acceptance_2026-12-04.json). The earlier review-copy receipts above describe historical files; no report binary or manifest digest is changed by this entry. Final report approval and regeneration/verification are still pending.

## Section 10 editorial scope (4 December 2026)

Section 10 is limited to documented member roles and technical sources/software. The original written guideline and the separate development provenance record remain intact. Methodological disclosures, prior attestations, original results and historical review copies are retained. The leader contribution synthesis, final card and report still require approval. This is a review draft, not a final submission.

## Closure review copy — 4 December 2026 (historical pre-approval receipt)

- Source: `Travel_V3-R2_Report_Section10_Review.docx` (SHA-256 `3015448858d49c3e4d5d4479d4b61caa86271856122f24b56e01e48af21e5c15`). The closure copy updates the cover/footer dates and Appendix B access status only; all eight table XML bodies are unchanged. Six pages; pages 2–5 differ visually only in the footer date.
- `Travel_V3-R2_Report_Closure_Review.docx`: SHA-256 `518088c226bc713e4c49afa420187da4dc1bea2e5ca848caa3c1b6fc97960974`.
- `Travel_V3-R2_Report_Closure_Review.pdf`: SHA-256 `b2ba466e1e51df486edbac0beb8ce0fb20fbac7058f4d49e729589a0f72dbf2a`.
- External-account access evidence accepted on 4 December; marker-specific arrangements, card publication/readback, final leader review, recording and submission remain pending. The separate provenance record, methods and original RC3 files remain intact. Review files are held separately; the submission manifest remains unchanged.

## Leader approval (4 December 2026)

The leader approved the exact Closure Review DOCX and PDF identified by the SHA-256 digests above, rechecked against the actual files. See [approval record](../review/leader_release_approvals_2026-12-04.json). This supersedes the pending approval status of the review copy; no report bytes were changed. Packaging, final manifest verification and submission remain separate steps. No merge or publication authorized.

## Submission candidate (4 December 2026)

The approved Closure Review source was used without altering methods, results, member roles, source disclosures or tables. Only the cover status and Appendix B approval-status sentence changed. Six pages; all eight table XML bodies equal; pages 2–5 visually identical. The actual DOCX and PDF were generated and hashed; exact candidate approval was granted on 4 December. See [candidate receipt](../review/submission_report_candidate_2026-12-04.json). The existing RC3 manifest and its hashes remain unchanged pending final package verification. The candidate approval record separately captures permission to merge after final checks and instruct the Hub owner after the merge; this is not submission.
