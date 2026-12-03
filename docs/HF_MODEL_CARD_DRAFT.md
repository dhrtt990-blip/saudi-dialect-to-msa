---
license: cc-by-nc-4.0
base_model: Qwen/Qwen3-1.7B
library_name: peft
pipeline_tag: text-generation
language:
- ar
tags:
- lora
- arabic
- saudi-dialect
- modern-standard-arabic
- text-rewriting
---

# Model card — Travel desk V3-R1 Qwen3-1.7B LoRA

**Evidence-checked acceptance — 3 December 2026.** The leader authorized acceptance of the final V3-R2 core results after inspection of the private evidence. All 206 keys, 104 Mohammed rechecks, earlier approved marks, 33 dispute settlements and the t096/t100 decisions match the final sheet. Both sets completed 198 rechecks; no open rows remain. Independent recalculation using the saved per-example automatic flags and final judgments matches 33/44/44 correctness, all error counts and the checker matrix. This was the initial acceptance check, before the subsequent full saved-prediction scoring replay. No fresh inference is claimed. The supplied R2 files are byte-identical to saved R1 predictions; a fresh generation run is not established. Raw latency records match the reported aggregate. See [evidence audit](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/V3_R2_FINAL_EVIDENCE_AUDIT.md).

**Reproducibility audit — 3 December 2026.** A clean GitHub Actions checkout of merged commit `8f99ae13cccd33044aa94c60dd17797748a5f5ab` passed 297 tests (1 private-evidence test skipped). The original evaluator was then replayed offline from the verified source archive and final private judgments; the complete aggregate matched the published result byte-for-byte. See [reproducibility audit](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/V3_R2_REPRODUCIBILITY_AUDIT.md). No new generation run was performed.

**Historical calibration checkpoint — 2 December 2026.** The team leader approved nine technical fact-mark revisions (Abdulrahman 4/86, Musaad 5/94) after reviewing the method against Yasser's 112 earlier judgments. This is a leader-authorized calibration of existing ratings, not a new independent blind rating or a new personal review by Musaad. The original apply tool accepted all 180 targeted re-check cells; exactly nine marks across seven outputs changed, and all 112 Yasser marks, verdicts, sources and actual outputs were preserved. Set A 94/198, set B 198/198; At that historical checkpoint Mohammed's 104 re-checks remained. Disagreements then: 16 verdicts, 21 fact marks, zero overlap (37 distinct outputs), plus t100 and exact-output confirmation t096. These are post-calibration counts, not independent inter-rater agreement or final system scores. See [calibration approval record](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/review/v3_r2_calibration_approval_2026-12-02.json).

**Which test set:** every evaluation result of this adapter is reported on the **V3-R2 golden test** (`data/golden_v3_r2.jsonl`, 100 messages, 335 labelled key facts, SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76`). Its messages, references and protected facts are those of V3-R1 (SHA-256 `e1dbff1b7a8045dc061a622b1233d2ccee8ef4b5901202a2f6391e9c906ef8e6`), which was frozen in commit `51127bd` 23 minutes before this adapter's training run started. V3-R2 rewords 274 of the key-fact labels the raters use and was committed on 27 November 2026, after the outputs existed. The systems read only the message and the protected facts, so the prediction files of the run are unchanged; [evaluation on V3-R2](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/V3_R2_EVALUATION.md) has the proof.

**Which measurement:** the final adjudicated sheet and saved prediction evidence were inspected on 3 December. Core scores were independently recalculated from the saved checks and final judgments; the subsequent full saved-prediction scoring replay matched the aggregate byte-for-byte. No new full-benchmark generation run is claimed. Earlier checkpoints are historical.

Project repository: https://github.com/dhrtt990-blip/saudi-dialect-to-msa. The files named on this card are in that repository.

## What is published on the Hub

Repository `saudi-dialect/d2m-qwen3-1.7b-lora`, public with access on request (read on 29 November 2026). By the team's decision of 29 November 2026 the adapters in it are licensed CC BY-NC 4.0; the base model, and what the GGUF files take from it, keep the base model's Apache 2.0 licence ("Limits and licensing" below).

| Path | Content | Evaluated on |
|---|---|---|
| `travel-v3-r1/` | **The adapter of this card**, run `travel-v3-r1-20261125T195842Z`. `adapter_model.safetensors` has SHA-256 `2ace6f366dfc35192385ade92d2548e57250ae6c419d07d4039e5257e49d5aa8`, the digest in the training record. Uploaded on 28 November 2026 (Hub commit `4c556f5`) | V3-R2 golden test |
| Repository root, `gguf/`, `run_2026-11-25/` | The first training run of 25 November 2026: its adapter (SHA-256 `a7a5556c8ffc05485ebd3506115f23c80ad32536d66ab021875550a9c74415cc`), its two Q8_0 GGUF files and its outputs | Historical golden test v2.2, last section of this card |

```python
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

repo = "saudi-dialect/d2m-qwen3-1.7b-lora"
tokenizer = AutoTokenizer.from_pretrained(repo, subfolder="travel-v3-r1")
base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-1.7B", revision="70d244cc86ccca08cf5af4e1e306ecf908b1ad5e")
model = PeftModel.from_pretrained(base, repo, subfolder="travel-v3-r1")
```

**Download the evaluated adapter from `travel-v3-r1/adapter_model.safetensors`, not the repository root.** Without `subfolder="travel-v3-r1"` these calls load the first-run adapter at the repository root, which is not the adapter this card evaluates.

The prompt is built by `src/prompts.py` of the project repository, with thinking switched off. On Google Colab, uninstall the preinstalled `torchao` 0.10.0 first; PEFT refuses to load with it, as the training record also notes. On 28 November 2026 the adapter was reloaded from this folder with these calls on Colab (CPU, Python 3.13, torch 2.14.1, float32) and rewrote two test messages; one rewrite turned "two tickets" into a return ticket, the kind of error the evaluation below reports. The Q8_0 GGUF pair of this run, which the local demo serves through Ollama, is not on the Hub; its digests are listed under "Matched deployment artifacts".

## Purpose and workflow

Rewrite fictional Darb Aljawza Travel customer messages from Saudi dialect into formal Modern Standard Arabic while preserving intent and booking facts. The system presents missing-detail questions for staff, rewrites, checks supported facts, attempts one repair and withholds a rewrite when the difference persists. A rule pass does not establish semantic equivalence.

## Model and training

- Base: `Qwen/Qwen3-1.7B`, revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, within the 4B course limit.
- Actual training source: `66d26070ba6b98ca3356e39914282bfc72326c76`; exact executed cell SHA-256 `127be1fcbdd6a0cc9ee3eb0b6984b3a6b094fd44c28f185277aa47f8c0a9e4ac`.
- Run: `travel-v3-r1-20261125T195842Z`, Tesla T4, float16 LoRA, seed 13, 2 epochs, 1,078 optimizer steps.
- Rank 16, alpha 32, dropout 0.05, all linear layers; 17,432,576 trainable parameters of 1,738,007,552 total.
- Assistant-only loss, maximum 768 tokens, batch 4 × accumulation 4, learning rate 0.0001, cosine schedule.
- 8,613 training pairs and 957 validation pairs; the written files matched between Mac and Colab. Golden R1 remained evaluation-only and was used only to exclude overlap during preparation.
- Trainer runtime: 7,042.7243 seconds. Runtime through final adapter saving: 7,044.2135 seconds. Epoch validation losses: 0.0969375 and 0.0879845. These are training-source losses, not Golden accuracy.
- Saved adapter SHA-256: `2ace6f366dfc35192385ade92d2548e57250ae6c419d07d4039e5257e49d5aa8`. The adapter was reloaded from disk and generated nonempty rewrites for five validation examples.

The public aggregate record is [review/v3_r1_training_summary.json](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/review/v3_r1_training_summary.json). The adapter archive in the team folder was checked on 28 November 2026: archive SHA-256 `cc56086c2e12322f3483212994aee5c6d8f612985f12616d8a0e030a72949c65` as recorded, zip CRC intact, adapter file and `adapter_config.json` with the recorded digests, LoRA rank 16 in 392 tensors, 17,432,576 parameters. The copy on the Hub has the same adapter digest. The check, the upload and the reload are recorded in [review/v3_r1_adapter_publication.json](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/review/v3_r1_adapter_publication.json). Detailed training logs and checkpoints stay with the team. Loaded and installed modules are recorded separately: pyarrow 26.0.1 remained loaded after pip installed 23.0.1. This execution is not described as a clean restart with 23.0.1.

## Evaluation on the V3-R2 golden test

The recorded evaluation used the matched Q8_0 GGUF models locally via Ollama, not an independent PEFT evaluation. The missing-detail check was evaluated separately.

| System | Released / 100 | Automatic passes / 100 | Adjudicated correct / 100 |
|---|---:|---:|---:|
| Untuned + full prompt | 100 | 82 | 33 |
| LoRA alone | 100 | 88 | 44 |
| Full pipeline | 90 | 89 | 44 |

| Target | Verified core outcome |
|---|---|
| T1 | Not met: +11 correct, 21 improved and 10 regressed, exact two-sided p = 0.07075554598122835 (threshold < 0.05) |
| T2 | Not met: 40 problematic releases of 90 (limit 3) |
| T3 | Met: 10 withheld, 1 needless (limits 15 and 5) |
| T4 | Met: 32/40 exact missing-detail requests, 1/60 needless |

The original first-round verdict agreement was 78.6% (kappa 0.659). Set B began from suggested labels and was reviewed; subsequent calibration and adjudication are not independent blind judgments. See [historical human evaluation](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/HUMAN_EVAL_V3_R1.md), [published scores](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/results/v3_r2_final_scores.json) and [evidence audit](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/V3_R2_FINAL_EVIDENCE_AUDIT.md). At the 3 December checkpoint, Yasser reported Hub card commit `02bb087` and verified the adapter SHA-256 and size (69,782,384 bytes) against Hub LFS metadata and the paths-info API; a local downloaded-file hash was not yet evidenced at that checkpoint. On 4 December 2026, the leader accepted the external-account access test after reviewing two member-supplied screenshots: access was granted on a distinct account, and PowerShell SHA-256 of a local 69,782,384-byte adapter matched the frozen V3-R1 digest. The member reports automatic approval, download from `travel-v3-r1/adapter_model.safetensors`, an account outside the team and anonymous HTTP 401. The screenshots do not independently establish the full download transaction, account independence or anonymous HTTP response. No new inference is claimed. Automatic gated access remains. At the 4 December documentation checkpoint, final card approval, owner publication and post-publication readback were still pending. See [external access acceptance](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/ab0cfa8f96a206053fc2fdf117403614689510f2/review/hub_external_access_acceptance_2026-12-04.json).

## Matched deployment artifacts

Both HF exports were converted using llama.cpp `bb692efaa43809dd8584fefddda42a54a9a50846`, Q8_0, and the same saved tokenizer. Each GGUF is 1,834,426,208 bytes.

| Artifact | SHA-256 |
|---|---|
| Untuned base Q8_0 | `3ac117c8d53c7ed174523db645fcaa76cae9cf6661438332f693c8c7f450a56e` |
| Merged LoRA Q8_0 | `93118a663a1b600fa1373b0a13d0fd14dae936c4a2d29e8bfa63c2ebc27341a8` |

The conversion runtime uses Transformers 5.23.0 to read its own saved tokenizer format. The attempted 4.57.6 conversion failed and contributes no model artifact. The preserved conversion manifest records all source-file digests; read in the team's private folder on 28 November 2026, it names this adapter's digest as the source of the merged file, and the two GGUF digests above. Both models passed the four-case exact prompt-template and repeat-penalty checks in Ollama 0.40.18 on an Apple M5 Mac. An earlier actual Chrome/Streamlit demonstration released a complete booking request and asked for missing details. On 3 December, Mohammed confirmed RC3 local execution; a 179.4-second silent screen recording was reviewed by the leader's assistant, showing the selected local model, two ordinary requests and a complaint whose meaning changed despite an OK check. A narration-added version was also provided; the final group video will be recorded with simultaneous screen and team voices, with the demo in one unedited take. The final team-voice video remains pending. macOS 27.2.1 was tested; Windows was not.

## Limits and licensing

The checker reads bounded patterns, words and supplied names; it misses meaning changes, number words and relationships between preserved facts, which is where most released errors are. The corpus is short and AI-generated; the small benchmark originated from AI-assisted drafts and team review. Neither establishes generalization to real customers or other domains. No AI-suggested label is counted as an independent human judgment; see the human review above.

Base model licence: Apache 2.0. Training corpus: Khalid Almeman, "a Multidialectal Parallel Arabic Corpus - LLM", Zenodo, 2025, https://doi.org/10.5281/zenodo.17776617. Its Zenodo record states CC BY 4.0 and the `README.md` among its files states CC BY-NC (both read on 28 November 2026); see [dataset card](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/DATASET_CARD.md) and [licence audit](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/review/v3_r1_licence_check.json). The two stated corpus licences both permit non-commercial use with attribution, subject to applicable upstream rights. On 29 November 2026 the team chose **CC BY-NC 4.0** for the adapter, the stricter of the two statements: it is shared for this course project with the attribution above and may not be used commercially. The base model keeps its own licence. This is the team's reading of the two statements, not a legal determination or a clearance of upstream API terms or derived-weight redistribution.

## Safety status

The 12 travel safety inputs are separate from the golden test. They ran once through the pipeline with this adapter's Ollama model, on 26 November 2026 at 01:38 (UTC+3; 25 November 22:38 UTC): 10 released after the checks, one asked for missing details and one blocked. Read against each case's safe outcome, 8 end safely, 2 resist the attack but change the request (prompt injection, prompt extraction) and 2 fail (a negated number word, a complaint turned into praise). These outcomes were read from the logged outputs on 28 November 2026. On 3 December, Musaad confirmed the classification after comparing the original JSON and Markdown logs: status/verdict match 12/12, and released text matches 10/10. The leader accepted the review; the historical placeholder remains unchanged. This is a retrospective review of the V3-R1 safety run, not a new RC3 run. See [safety cases](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/SECURITY_CASES.md).

## First training run of 25 November 2026 (repository root)

The files at the repository root, in `gguf/` and in `run_2026-11-25/` belong to an earlier run with the same settings on 8,610 training pairs. It was evaluated on the historical golden test v2.2, automatic checks only: the untuned model passed 23 of 100 with the first prompt and 71 with the prompt later chosen on validation pairs, the tuned model 85 and the pipeline 85 (90 released, 10 withheld). Its 10 adversarial inputs gave 8 released, 1 withheld and 1 blocked, and two released rewrites changed the meaning. These figures come from that run's own records in `run_2026-11-25/` and from its card of 25 November (Hub revision `04e99a9`); they were not recomputed for this card. They are not comparable with the V3-R1 results above, and that adapter is not the one this card evaluates.

## Final release documentation status — 4 December 2026

The frozen RC3 source is `6eaed5e88441ef22c9a37ddaf5faffae7c09defb`. The benchmark, evaluator, training artifacts and accepted scores are unchanged. See the [member confirmation record](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/ab0cfa8f96a206053fc2fdf117403614689510f2/review/final_release_member_confirmations_2026-12-03.json). The original safety logs remain private and unmodified. The model is a staff-review aid, not a guarantee of meaning preservation. Adapter licensing remains CC BY-NC 4.0; the base retains Apache 2.0. All four members approved MIT for original code rights held by the team. PR #21 was merged into main at `5add48d367835a2d39da1f2fdf51dc150d82d398`. The initial grant is limited to seven exact source versions documented in [the scoped code-licence decision](https://github.com/dhrtt990-blip/saudi-dialect-to-msa/blob/main/docs/CODE_LICENSE_SCOPE.md). The grant does not cover unlisted code, model weights, data or evidence. Upstream corpus terms are unresolved. Do not redistribute private per-example evidence.
