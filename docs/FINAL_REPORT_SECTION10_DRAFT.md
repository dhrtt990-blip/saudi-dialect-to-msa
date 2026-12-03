# Section 10 — proposed update for the existing RC3 report

Applied to a separate documentation-review copy of the exact editable RC3 source after checking its SHA-256, existing wording and preserving all eight tables. See the report receipt below. Do not replace the report with this excerpt. This is a draft, not an adopted submission report.

**Mohammed —** Golden t051–t075 and peer confirmation t076–t100; 104 Set A rechecks, final adjudication documentation, local evaluation and timings, demo preparation and benchmark script; training-data preparation, LoRA training and export, GGUF conversion and safety execution (member-confirmed). His confirmation does not assert sole responsibility.

**Musaad —** Golden t076–t100 and peer confirmation t051–t075; 94 Set A rechecks with subsequent leader-authorized calibration (five technical changes, 89 retained); retrospective review of all 12 saved safety cases and results narration preparation (member-confirmed). No independent blind re-rating or new safety run is claimed.

**Yasser —** Golden t026–t050 and peer confirmation t001–t025; 116 initial Set B ratings and 112 V3-R2 rechecks; saved-prediction scoring, V3-R2 linkage and tests, overlap audit, error analysis, course audit, Hub adapter/card publication and Problem Statement script (member-confirmed in task file, checked against RC3 records). External-account access evidence was accepted by the leader on 4 December; final model-card approval, publication and readback remain pending.

**Leader —** project lead and repository maintainer; benchmark freezes, reviews and release governance; Golden t001–t025 and peer t026–t050; Set B (90 initial ratings, 86 rechecks); authorized calibration, adjudication and results; directed reproducibility review, QA and scoped licensing. See [evidence record](LEADER_CONTRIBUTIONS.md). Personal review of the synthesis remains pending; prior explicit attestations and decisions are preserved. External software and corpus attribution remain in Section 10. Development provenance is consolidated in the separate source record referenced in Appendix B.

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
