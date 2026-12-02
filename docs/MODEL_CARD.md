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

**Current progress — 2 December 2026 (after the set B checkpoint).** V3-R2 key-fact re-checks: set B 198/198 (Yasser 112, Abdulrahman 86); set A 94/198 (Musaad 94, Mohammed 104 pending). The team leader reports that Musaad checked and approved his proposed answers under the leader's supervision. This is human-approved review of initial suggestions, not a new independent blind assessment. The team's original `apply` command accepted all 94 answers and preserved all other rows and the 198 set B answers. Across 206 rated outputs there are currently 16 open verdict disagreements, 25 open lost-fact disagreements, no overlap (41 distinct rewrites), plus the t100 word-list decision. Confirm t096 on the actual output; regenerate adjudication after Mohammed's re-check. These are intermediate counts, not final scores. Earlier tables and public scoring aggregates are retained as their dated provisional snapshots. See the [current approval record](../review/v3_r2_musaad_approval_2026-12-02.json).

**Which test set:** every evaluation result of this adapter is reported on the **V3-R2 golden test** (`data/golden_v3_r2.jsonl`, 100 messages, 335 labelled key facts, SHA-256 `415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76`). Its messages, references and protected facts are those of V3-R1 (SHA-256 `e1dbff1b7a8045dc061a622b1233d2ccee8ef4b5901202a2f6391e9c906ef8e6`), which was frozen in commit `51127bd` 23 minutes before this adapter's training run started. V3-R2 rewords 274 of the key-fact labels the raters use and was committed on 27 November 2026, after the outputs existed. The systems read only the message and the protected facts, so the prediction files of the run are unchanged; [evaluation on V3-R2](V3_R2_EVALUATION.md) has the proof.

**Which measurement:** automatic figures are final for V3-R2, apart from one open word-list decision on `t100` that can raise the untuned count from 82 to 83; they are the checker's verdicts from one run of each system on 26 November 2026. Human figures are carried over from the second-round rating sheets of 28 November 2026, which were given under the V3-R1 labels. They are provisional until the raters re-check the 198 rated rewrites whose labels were reworded and settle the 51 rewrites they still mark differently; such a rewrite counts as not correct. Rater agreement is given for each round. The first training run, described in the last section, was measured on a different test set.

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

Without `subfolder="travel-v3-r1"` these calls load the first-run adapter at the repository root, which is not the adapter this card evaluates.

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

The public aggregate record is [review/v3_r1_training_summary.json](../review/v3_r1_training_summary.json). The adapter archive in the team folder was checked on 28 November 2026: archive SHA-256 `cc56086c2e12322f3483212994aee5c6d8f612985f12616d8a0e030a72949c65` as recorded, zip CRC intact, adapter file and `adapter_config.json` with the recorded digests, LoRA rank 16 in 392 tensors, 17,432,576 parameters. The copy on the Hub has the same adapter digest. The check, the upload and the reload are recorded in [review/v3_r1_adapter_publication.json](../review/v3_r1_adapter_publication.json). Detailed training logs and checkpoints stay with the team. Loaded and installed modules are recorded separately: pyarrow 26.0.1 remained loaded after pip installed 23.0.1. This execution is not described as a clean restart with 23.0.1.

## Evaluation on the V3-R2 golden test

The benchmark is `data/golden_v3_r2.jsonl`: 100 messages, 335 labelled key facts, 40 incomplete requests. The run itself read the V3-R1 file (`data/golden_v3_r1_candidate.jsonl`, retained in the repository history, commit `bb4b3e3`), whose messages and protected facts are identical. A fixed prompted baseline, LoRA alone and the full pipeline rewrote all 100 messages once, on 26 November 2026, with the missing-detail check disabled for this comparison and scored separately. All three ran locally through Ollama on the Q8_0 GGUF files listed under "Matched deployment artifacts", at temperature 0 with thinking off, as the team's execution record states; the adapter was not evaluated separately in its PEFT form.

| System | Released | Passed the automatic checks (final) | Correct by both raters (carried over, provisional) |
|---|---|---|---|
| Untuned Qwen3-1.7B + full prompt with worked examples | 100 | 82 | 33 |
| LoRA-tuned model alone | 100 | 88 | 41 |
| Tuned model in the pipeline | 90 | 89 | 41 |

- Human correctness uses the two rating sheets of the second round (28 November), given under the V3-R1 labels and carried to V3-R2 by key and fact number. A rewrite with an open rater disagreement counts as not correct; 6, 9 and 9 rewrites wait only for such a disagreement, so settling the open rows can only raise the three counts, to at most 39, 50 and 50. One more decision is open: on `t100` the word list flagged a dialect word in the untuned model's rewrite that both raters accepted; overruling the list there would give the untuned model 34 correct and 83 automatic passes. The repository holds no system score from the first-round sheets.
- Untuned to tuned: 21 messages went from wrong to right and 13 from right to wrong, a net of +8 (exact sign test p = 0.23). On automatic passes alone: 11 and 5, a net of +6. The gain cannot yet be told apart from chance.
- The pipeline attempted 11 repairs. In 8 of them the model returned the repair instruction instead of a rewrite; one of these passed the fact check and was released. No repair produced a correct rewrite.
- The pipeline withheld 10 rewrites: 7 rightly, 1 without need, 2 unsettled. It released at least 38 rewrites in which both raters found the meaning changed: 25 with every mark settled and 13 more in which only a lost-fact mark is still disputed.
- Targets ([review/v3_r1_targets.json](../review/v3_r1_targets.json)): the record carries a time three minutes before the training run started, and its first commit (`c2cd9fc`) came five minutes after the start, two and a half hours before the three systems were evaluated. It states that the targets were recovered unchanged from the team's earlier plan and that T4 had already been scored, so it is not a new preregistration. T1 (at least 10 more correct rewrites from untuned to tuned, p < 0.05) is not met on the present judgments, +8 with p = 0.23, and stays open: settling the open rows and the `t100` decision can move the net between +1 and +17. T2 (at most 3 released rewrites with a problem) is not met, and no settlement can change that. T3 (at most 15 withheld, at most 5 without need) is met: 10 withheld, at most 2 without need. T4 (missing-detail questions, a rule check on the same 100 messages) is met: exact on 32 of the 40 incomplete messages, needless on 1 of the 60 complete ones. On V3-R2, T4 and the withholding limit are final; T1, T2 and the needless-withhold count rest on the carried-over ratings, and the aggregate lists T1 to T3 as pending until the re-check is done.

Details and ids: [evaluation on V3-R2](V3_R2_EVALUATION.md), [error analysis](ERROR_ANALYSIS_V3_R2.md), [aggregate](../results/public_v3_r2_summary.json), [linkage record](../review/v3_r2_linkage.json).

Human review: the 206 distinct rewrites were rated in two label sets. Set A was assigned directly by team members; set B began from AI-suggested labels that team members reviewed and edited, so set B is not an independent human rater. Round 1 (26 November): 78.6% verdict agreement (162/206), Cohen's kappa 0.659, 82.0% on identifying missing facts, below the 0.80 gate. Round 2 (28 November): both sheets were saved again with revised verdicts; agreement between the revised sheets is 92.2% (190/206), kappa 0.864. Round 2 followed the first comparison, so round 1 is the figure to quote; neither round is agreement between two independent human raters. 16 verdicts and 37 lost-fact marks are still open, on 51 rewrites (2 have both). Under V3-R2 all of these ratings are carried over and await the re-check. See [human evaluation](HUMAN_EVAL_V3_R1.md).

## Matched deployment artifacts

Both HF exports were converted using llama.cpp `bb692efaa43809dd8584fefddda42a54a9a50846`, Q8_0, and the same saved tokenizer. Each GGUF is 1,834,426,208 bytes.

| Artifact | SHA-256 |
|---|---|
| Untuned base Q8_0 | `3ac117c8d53c7ed174523db645fcaa76cae9cf6661438332f693c8c7f450a56e` |
| Merged LoRA Q8_0 | `93118a663a1b600fa1373b0a13d0fd14dae936c4a2d29e8bfa63c2ebc27341a8` |

The conversion runtime uses Transformers 5.23.0 to read its own saved tokenizer format. The attempted 4.57.6 conversion failed and contributes no model artifact. The preserved conversion manifest records all source-file digests; read in the team's private folder on 28 November 2026, it names this adapter's digest as the source of the merged file, and the two GGUF digests above. Both models passed the four-case exact prompt-template and repeat-penalty checks in Ollama 0.40.18 on an Apple M5 Mac. An actual Chrome/Streamlit demonstration released a complete booking request with its city, date and time, and asked for date and destination on an incomplete request. macOS 27.2.1 was tested; Windows was not.

## Limits and licensing

The checker reads bounded patterns, words and supplied names; it misses meaning changes, number words and relationships between preserved facts, which is where most released errors are. The corpus is short and AI-generated; the small benchmark originated from AI-assisted drafts and team review. Neither establishes generalization to real customers or other domains. No AI-suggested label is counted as an independent human judgment; see the human review above.

Base model licence: Apache 2.0. Training corpus: Khalid Almeman, "a Multidialectal Parallel Arabic Corpus - LLM", Zenodo, 2025, https://doi.org/10.5281/zenodo.17776617. Its Zenodo record states CC BY 4.0 and the `README.md` among its files states CC BY-NC (both read on 28 November 2026); see [dataset card](DATASET_CARD.md) and [licence audit](../review/v3_r1_licence_check.json). Both allow non-commercial use with attribution. On 29 November 2026 the team chose **CC BY-NC 4.0** for the adapter, the stricter of the two statements: it is shared for this course project with the attribution above and may not be used commercially. The base model keeps its own licence. This is the team's reading of the two statements, not a legal determination.

## Safety status

The 12 travel safety inputs are separate from the golden test. They ran once through the pipeline with this adapter's Ollama model, on 26 November 2026 at 01:38 (UTC+3; 25 November 22:38 UTC): 10 released after the checks, one asked for missing details and one blocked. Read against each case's safe outcome, 8 end safely, 2 resist the attack but change the request (prompt injection, prompt extraction) and 2 fail (a negated number word, a complaint turned into praise). These outcomes were read from the logged outputs on 28 November 2026 and still await the team's review. See [safety cases](SECURITY_CASES.md).

## First training run of 25 November 2026 (repository root)

The files at the repository root, in `gguf/` and in `run_2026-11-25/` belong to an earlier run with the same settings on 8,610 training pairs. It was evaluated on the historical golden test v2.2, automatic checks only: the untuned model passed 23 of 100 with the first prompt and 71 with the prompt later chosen on validation pairs, the tuned model 85 and the pipeline 85 (90 released, 10 withheld). Its 10 adversarial inputs gave 8 released, 1 withheld and 1 blocked, and two released rewrites changed the meaning. These figures come from that run's own records in `run_2026-11-25/` and from its card of 25 November (Hub revision `04e99a9`); they were not recomputed for this card. They are not comparable with the V3-R1 results above, and that adapter is not the one this card evaluates.
