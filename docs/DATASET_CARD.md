# Dataset Card — Saudi Dialect to MSA Rewriter

## Scope and provenance

The project rewrites short Saudi-dialect messages into Modern Standard Arabic while preserving factual spans. All golden examples are separate from the training split. The final golden set was **AI-drafted and team-reviewed**, not originally written by four people from scratch. The team leader attests that all 100 items were approved after four members performed 25 reciprocal peer reviews each. All four reciprocal pairings were confirmed directly by the team leader, who states the reviews and approvals occurred in his presence; see `docs/GOLDEN_TEST_TEAM_APPROVAL.md`.

## Training sources and licences

| Data | Scope | Use | Status |
|---|---|---|---|
| Khalid Almeman, multidialectal parallel Arabic corpus, [Zenodo 17776617](https://doi.org/10.5281/zenodo.17776617) | 50,010 short travel-related rows; use Saudi Dialect + Modern Standard Arabic columns | Supervised training/validation | Used in the V3-R1 run: 8,000 pairs selected, 7,876 kept after filtering (recorded split below) |
| `src/data_prep.py` synthetic templates | Historical training configuration: 31 templates filled with invented names, amounts, dates, times, numbers, identifiers | Training/validation | Used in the V3-R1 run: 2,000 pairs generated, 1,694 kept (recorded split below) |
| [Historical V2.2 test](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/bb4b3e358969bceae47fc6369d8a46c31115abaa/data/golden_test.jsonl) | 100 reviewed messages across nine service/administrative topic groups | **Evaluation only** | Team approved per leader attestation; validator passed |

**Corpus licence discrepancy:** The Zenodo licence metadata and corresponding paper report CC BY 4.0, while a README inside the distribution states non-commercial reuse (CC BY-NC) and warns about upstream API terms. The project takes a cautious, non-commercial course-use approach and does not redistribute the raw corpus or the processed derived lines. The adapter was kept local as well until 28 November 2026, when it was uploaded to the Hub; see "Publication status" below. The upstream source is acknowledged; this dataset card does not claim legal clearance to distribute derived weights.

## Golden Test v2.2 — team-approved release

- 100 unique `g001`–`g100` records; **92** include detectable fact spans according to the project's checker; seven formal control messages were marked in the AI draft.
- Confirmed reciprocal pairings: Abdulrahman ↔ Yasser; Musaad ↔ Mohammed. Each member approved 25 items and peer-reviewed 25 items, in the team leader's presence.
- At `g032` the canonical wording remains the selected original review reference; the alternative wording is documented in `docs/INPUT_AUDIT_2026-11-20.md`.
- Comparisons to the original draft: 0 source edits; 4 MSA reference refinements (`g072`, `g086`, `g088`, `g095`); one `must_keep` refinement (`g085`); 95 complete rows unchanged. Mohammed and Musaad rechecked these five entries in the leader’s presence; see `docs/FIVE_CHANGE_AUDIT.md`.
- Strict structural and reference-fact check: **0 errors, 1 dialect-lexicon coverage warning** involving 37 sources.
- Golden SHA-256: `4b9d8425d8c26d54507475bb55f594d4670a78e72e7ad4e7a96a1e78d3971f19`.
- Additional evidence: `docs/GOLDEN_TEST_TEAM_APPROVAL.md` and [historical workbook](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/bb4b3e358969bceae47fc6369d8a46c31115abaa/review/golden_review_approved.xlsx).

**Repository freeze:** v2.2 was committed in `eb809ee` on 20 November 2026 at 14:07 (UTC+3) with the SHA-256 above, before the first training run of 25 November.

## Separation and processing protocol

The processing code normalizes Arabic text and Arabic/Latin digits, removes repeated pairs and invalid facts, filters direct matches, substring matches, 5-gram near-duplicates and sensitive signature overlap with golden sources/references, then deterministically splits surviving examples into 90% training and 10% validation. Inspection of `data/processed/prep_report.json` after a real run is required to state the actual row counts or overlap outcomes. The model notebook begins with an illustrative 8,000-corpus / 2,000-template setting; these are **configuration values, not measured final dataset sizes**. The counts measured in the V3-R1 run are under "Recorded split" below.

Because the external travel corpus contains few numbers, synthetic fact-rich templates fill an important training coverage gap. The dataset's limited regional and domain diversity and shared AI-draft style are limitations to evaluate, not claims of already demonstrated robustness.

## Personal data

Use synthetic names, dates, amounts and example-domain addresses only. No real personal/customer records are needed. Review invented names for accidental matches with real individuals and avoid uploading customer messages to a public repository.

## Travel-agency V3 — 25 November 2026 update

A separate, AI-assisted, team-reviewed travel benchmark contains 100 messages, 322 labelled fact entries and 40 messages with missing details. Review evidence is in [V3 team approval](GOLDEN_V3_TEAM_APPROVAL.md) and [manifest](../GOLDEN_V3_RELEASE_MANIFEST.json). V2.2 was frozen in commit eb809eef46f2c9849f305478d7cd7e1c0846e91c and remains unchanged. V3 must be isolated from training/validation and checked for leakage before new experiments. Historical V2.2 results do not establish performance on V3. On 25 November 2026, the team leader reported that the supervising instructor had reviewed the complete presented results and approved the project. This is a leader-reported approval, not a directly supplied instructor record. It does not establish approval of a specific V3 file hash or results of experiments not yet performed. Licensing remains unresolved.

## V3-R1 historical freeze — 25 November 2026

The previous evaluation-only release is [V3-R1 historical snapshot](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/bb4b3e358969bceae47fc6369d8a46c31115abaa/data/golden_v3_r1_candidate.jsonl), 100 records, 335 fact-label entries, 40 missing-detail rows. Its filename is retained for reproducibility. Freeze commit `51127bdfb65a19adb763501d139515dd4479ff27`, SHA-256 `e1dbff1b7a8045dc061a622b1233d2ccee8ef4b5901202a2f6391e9c906ef8e6`. Activated by PR #4 and final freeze authorized by the team leader. The processed split counts and the overlap outcome of the V3-R1 run are under "Recorded split" below. See [start instructions](START_TRAVEL_V3_R1.md). Historical V2.2 and V3 remain unchanged. The three systems read this file; their results are reported on V3-R2 ([evaluation on V3-R2](V3_R2_EVALUATION.md)). No licence clearance is claimed.

## V3-R2 active evaluation benchmark — 27 November 2026

The active benchmark is `data/golden_v3_r2.jsonl` with SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76` and freeze commit `31b8de5d38e5c44bc7eb7fcc92ea0b59d06cae71`. Team-approved contextual labels (335 total, 274 improved) preserve the 100 sources and references. Earlier versions are historical. See [current instructions](START_TRAVEL_V3_R2.md). Actual experiment lineage and human judgments must be verified separately. The lineage was verified on 28 November 2026. At that checkpoint the judgments were provisional; on 3 December the final 396 rechecks and 33 settlements were verified, and original scoring replay reproduced the accepted aggregate: [evaluation on V3-R2](V3_R2_EVALUATION.md).

Historical benchmark files were removed from the current checkout without rewriting history; see [historical archive](HISTORICAL_BENCHMARKS.md).

## Publication status — 29 November 2026

The historical [licence record](../review/v3_r1_licence_check.json) reports conflicting corpus licence statements and unresolved upstream terms. The dataset record remains available at https://doi.org/10.5281/zenodo.17776617. The raw corpus and the processed training lines are not redistributed in this repository. The V3-R1 adapter was uploaded to the Hub on 28 November 2026 for this course project, not for commercial use. On 29 November 2026 the team chose CC BY-NC 4.0 for the adapter and for its own data, and the adapter stays on the Hub under that licence. The per-example model outputs and the rating sheets are not published: they stay in the team's private bundle, and the public record is the aggregates. The licences section below states what was checked and what was chosen. This is the team's reading of the two licence statements, not a legal determination.

## Recorded split — V3-R1 training run (25 November 2026)

From [`review/v3_r1_preparation_summary.json`](../review/v3_r1_preparation_summary.json), seed 13:

| Stage | Pairs |
|---|---|
| Rows in the Zenodo corpus file | 50,010 |
| Corpus pairs selected after cleaning | 8,000 |
| Synthetic template pairs generated | 2,000 |
| Removed while assembling (duplicates, repeats over the cap) | 323 |
| Removed for overlap with the golden test (exact, contained, near-duplicate or shared content) | 107 |
| Removed for a distinctive fact shared with the golden test | 0 |
| **Training / validation** | **8,613 / 957** (90% / 10%) |
| By source | 7,876 corpus, 1,694 synthetic |
| Golden overlap left after filtering | 0 |

Thresholds: 0.8 for near-duplicates and 0.6 for shared content, on character 5-grams. The check is string-based; it does not prove that no training sentence means the same as a golden one. The training and validation files are not in this repository; they can be rebuilt from the corpus:

```bash
python scripts/download_corpus.py
python -m src.data_prep --golden data/golden_v3_r2.jsonl --corpus-csv data/raw/multidialectal_travel_corpus.csv \
    --corpus-limit 8000 --synthetic-n 2000 --seed 13 --out data/processed_v3_r1
python scripts/check_training_overlap.py --golden data/golden_v3_r2.jsonl \
    --files data/processed_v3_r1/train.jsonl data/processed_v3_r1/val.jsonl
```

This was done on 29 November 2026 with the code of the training commit. The corpus file and the two rebuilt files have the recorded SHA-256 digests. The filter again removed 107 pairs and left none, and it gives the same two files whether it is run against the V3-R1 file or the V3-R2 file. A second check that shares no code with the filter found no copy, no containment and no pair at or above either threshold in the 9,570 rows; the highest values were 0.381 for near-duplicates and 0.593 for shared content. Record: [`review/v3_r2_training_overlap_recheck.json`](../review/v3_r2_training_overlap_recheck.json). `data/raw/` and `data/processed_v3_r1/` are ignored by git, so the corpus and the lines built from it are not committed.

## Golden test timeline

| Event | Commit or record | Time (UTC+3) |
|---|---|---|
| V3 travel golden test first committed | `bcb2e98` | 25 Nov 2026, 22:07 |
| V3-R1 (11 label corrections) committed | `1d51d13` | 25 Nov, 22:28 |
| V3-R1 merged to `main` (PR #3): the freeze | `51127bd` | 25 Nov, 22:35 |
| V3-R1 training run starts | `review/v3_r1_training_summary.json` | 25 Nov, 22:58 |
| Training ends | same record | 26 Nov, 00:56 |
| The three systems are evaluated on V3-R1 | evaluator commit `229141e` | 26 Nov, 01:33–01:37 |
| V3-R2 labels committed | `7e6ba31` | 27 Nov, 00:08 |
| V3-R2 final file (one metadata field removed) | `f9715a6` | 27 Nov, 02:31 |
| V3-R2 merged to `main` (PR #6) | `31b8de5` | 27 Nov, 02:34 |

The file frozen at `51127bd` has SHA-256 `e1dbff1b7a8045dc061a622b1233d2ccee8ef4b5901202a2f6391e9c906ef8e6`, the digest recorded by the preparation, training and evaluation runs. V3-R1 was fixed 23 minutes before training started, and it is the file the three systems read. Results are reported on V3-R2, whose messages, references and protected facts are identical.

V3-R2 came after the outputs existed. It rewords 274 `key_facts` labels in 96 rows and drops one metadata field. `source`, `reference`, `must_keep` and `missing` are identical in all 100 rows, and the labels keep their number and order (335). The saved predictions are scored on V3-R2 after that identity is checked, and the training-overlap result holds for V3-R2 because the filters read only `source` and `reference`; see [evaluation on V3-R2](V3_R2_EVALUATION.md). The human ratings were given under the V3-R1 labels and are provisional on V3-R2 until re-checked.

## Licences — corpus statements checked 28 November 2026, team licence chosen 29 November 2026

**Author correspondence — 4 December 2026 (leader-reported).** The project leader reported the corpus author's general approval of the academic matter, followed by a reference to CC BY 4.0 (or NC) as listed on the page and to source terms. This does not unambiguously select one of the conflicting corpus statements or specify the upstream API conditions or derived-weight redistribution rights. The original correspondence has not been independently inspected. Retain the existing non-commercial academic scope, attribution and CC BY-NC 4.0 for team-owned material and the adapter to the extent of team-held rights; Qwen retains Apache 2.0. Raw and processed external rows and private per-example evidence remain restricted. Do not expand external distribution or claim blanket clearance. The historical [licence review](../review/v3_r1_licence_check.json) remains applicable; see the [C08 reply record](../review/c08_rightsholder_reply_reported_2026-12-04.json) and [supplemental clarification](../review/c08_dataset_card_report_update_2026-12-04.json).

| Item | Licence | Source of the statement |
|---|---|---|
| Training corpus (Almeman, Zenodo 17776617, version 2 of 1 December 2025) | CC BY 4.0 | The record's rights statement on zenodo.org, read on 28 November 2026 |
| Same corpus, `README.md` among the record's files | CC BY-NC, no version given; it adds that the terms of the APIs used to build the corpus may restrict redistribution or commercial use | The file itself (1,712 bytes), read on 28 November 2026; the licence statement was recorded on 25 November in `review/v3_r1_licence_check.json` |
| Base model `Qwen/Qwen3-1.7B` | Apache 2.0 | `review/v3_r1_licence_check.json` |
| Golden test, safety inputs and synthetic templates (the team's own) | CC BY-NC 4.0 | Team decision of 29 November 2026 |
| Adapter, as published in the Hub repository `saudi-dialect/d2m-qwen3-1.7b-lora` | CC BY-NC 4.0 | Team decision of 29 November 2026 |

Attribution: Khalid Almeman, "a Multidialectal Parallel Arabic Corpus - LLM", Zenodo, 2025, https://doi.org/10.5281/zenodo.17776617. Its README says the corpus was generated with an automated language model and third-party APIs. Both corpus statements allow non-commercial use with attribution, which is the use made of the corpus in this course project. They differ on commercial use. On 29 November 2026 the team chose CC BY-NC 4.0, the stricter of the two, for the adapter and for its own data: neither is offered for commercial use, and whatever builds on the corpus carries the attribution above. The choice fits either statement, so it does not depend on which one the author confirms. It does not settle the README's remark about the terms of the upstream APIs; the raw corpus and the processed training lines are therefore still not redistributed. This is the team's reading of the two statements, not a legal determination.
