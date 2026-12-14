# Saudi Arabic at the travel booking desk

Rewrites a customer's Saudi-dialect message into formal Modern Standard Arabic (MSA) for travel-agency staff, while keeping the request, tone and booking details (dates, numbers, booking codes).

**KAUST Academy — NLP Applications, 2026.** Team: Abdulrahman Mastour Alharthi (lead), Yasser Mansour Alhajlah, Mohammed Adeeb Alrashdi, Musaad Obaied Saad Alqahtani.

| | |
|---|---|
| Fine-tuned model | Qwen3-1.7B + LoRA, adapter in [`travel-v3-r1/`](https://huggingface.co/saudi-dialect/d2m-qwen3-1.7b-lora/tree/main/travel-v3-r1) on the Hugging Face Hub ([model card](https://huggingface.co/saudi-dialect/d2m-qwen3-1.7b-lora)) |
| Golden test | [`data/golden_v3_r2.jsonl`](data/golden_v3_r2.jsonl) — 100 messages, frozen before training (commit `51127bd`) |
| Final scores | [`results/v3_r2_final_scores.json`](results/v3_r2_final_scores.json) |
| Naming | *V3-R2* is the frozen golden test (frozen 27 Nov, commit `31b8de5`); the model evaluated on it is the `travel-v3-r1` adapter — V3-R2 only reworded rater labels, so no retraining was needed |
| App | [`app/streamlit_app.py`](app/streamlit_app.py) — Streamlit, right-to-left Arabic, model served locally by Ollama |

## Example (golden test t013)

| | Text |
|---|---|
| Customer (Saudi) | نبي نحجز باقة شهر عسل للمالديف 7 ليالي، السفر يوم 3/1/2027 |
| System output (MSA) | نريد حجز باقة شهر عسل إلى المالديف 7 ليالٍ، والسفر يوم 3/1/2027. |

The destination, the 7 nights and the date are preserved. Staff still review the meaning before acting.

## How the system works

```
message ─► input checks ─► missing details? ──yes──► ask the agent for them (no model call)
                                 │ no
                                 ▼
                   fine-tuned Qwen3-1.7B (Ollama, local)
                                 ▼
                 fact check: numbers, dates, codes, names
                   │ pass                    │ fail
                   ▼                         ▼
           release draft            one repair attempt ─► still fails ─► show original + reason
```

Code: [`src/pipeline.py`](src/pipeline.py) (flow), [`src/needs.py`](src/needs.py) (missing details), [`src/facts.py`](src/facts.py) (fact check), [`src/prompts.py`](src/prompts.py) (prompt), [`src/safety_check.py`](src/safety_check.py).

## Results on the golden test (100 messages)

| System | Released | Automatic pass | Correct (human-adjudicated) |
|---|---:|---:|---:|
| Untuned Qwen3-1.7B, 4-shot prompt | 100 | 82 | **33** |
| Fine-tuned (LoRA) | 100 | 88 | **44** |
| Full pipeline (LoRA + checks) | 90 | 89 | **44** |

A rewrite counts as correct only if it is released, passes the automatic checks, keeps the meaning in formal Arabic and keeps every labelled fact.

| Target | Result |
|---|---|
| T1: gain ≥ 10 and p < 0.05 | Not met — +11 (21 improved, 10 regressed), exact sign test p = 0.071 |
| T2: ≤ 3 problematic releases | Not met — 40 of 90 released drafts had problems |
| T3: ≤ 15 withheld, ≤ 5 needless | Met — 10 withheld, 1 needless |
| T4: ≥ 80% exact missing-detail questions | Met — 32/40 exact, 1/60 needless |

The baseline used a 4-shot prompt and the tuned model its zero-shot training prompt, so the +11 cannot be attributed to LoRA alone. Error analysis: [`docs/ERROR_ANALYSIS_V3_R2.md`](docs/ERROR_ANALYSIS_V3_R2.md). Safety (10 adversarial inputs + 2 controls): [`docs/SECURITY_CASES.md`](docs/SECURITY_CASES.md).

## Quick start from a clean clone (no model needed)

Python 3.11+ (tested on 3.13). Use a full clone, not `--depth 1`: some tests read files from Git history.

```bash
git clone https://github.com/dhrtt990-blip/saudi-dialect-to-msa
cd saudi-dialect-to-msa
python -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt        # pinned; full set in requirements.lock.txt

python -m pytest -q                                   # one private-evidence test is skipped
python -m src.validate_golden data/golden_v3_r2.jsonl # checks the golden test: 100 rows, 0 errors
python scripts/check_final_score_aggregate.py         # checks the published scores
D2M_APP_ENGINE=mock streamlit run app/streamlit_app.py   # app with a rule-based stand-in (no model)
```

On Windows: `set D2M_APP_ENGINE=mock` on its own line, then `streamlit run app\streamlit_app.py`. `run_local.bat` runs the tests and dry runs in one step.

## Run with the fine-tuned model (local demo)

1. Install [Ollama](https://ollama.com) and get the merged Q8_0 GGUF (1.83 GB) — see the [model card](docs/MODEL_CARD.md) for files and checksums.
2. Register it in Ollama:
   ```bash
   python scripts/make_modelfile.py --gguf models/<tuned>.gguf
   ollama create travel-v3-r1-lora -f Modelfile
   ```
3. Start the app (verifies the golden test and the model first). Use the port your Ollama listens on; the recorded demo used 11439:
   ```bash
   bash scripts/start_demo.sh "$PWD" http://127.0.0.1:11439
   ```

Demo machine: Apple M5 Mac, 16 GiB RAM, Ollama 0.40.18. Warm request: median 0.96 s ([`docs/LOCAL_PERFORMANCE_AND_DEMO.md`](docs/LOCAL_PERFORMANCE_AND_DEMO.md)).

## Training

Notebook: [`notebooks/train_qwen3_lora_colab.ipynb`](notebooks/train_qwen3_lora_colab.ipynb) (Google Colab, Tesla T4), packages pinned in [`requirements-train.txt`](requirements-train.txt).

- Base: `Qwen/Qwen3-1.7B` (1.72B parameters)
- LoRA: rank 16, alpha 32, dropout 0.05, all linear layers — 17.4M trainable parameters
- 8,613 training / 957 validation pairs, 2 epochs, lr 1e-4 cosine, max 768 tokens, effective batch 16, seed 13
- Training time: 117 minutes

## Data

| Source | Use | Size | Licence |
|---|---|---:|---|
| [Almeman parallel travel corpus](https://doi.org/10.5281/zenodo.17776617) | train / validation | 7,876 pairs | CC BY 4.0 on Zenodo, CC BY-NC in the archive README (unresolved; used non-commercially) |
| Team templates (synthetic) | train / validation | 1,694 pairs | CC BY-NC 4.0 |
| Golden test V3-R2 | evaluation only | 100 | CC BY-NC 4.0 |
| Safety inputs | evaluation only | 12 | CC BY-NC 4.0 |

Pairs overlapping the golden test (107) were removed before training; check with [`scripts/check_training_overlap.py`](scripts/check_training_overlap.py). Details: [`docs/DATASET_CARD.md`](docs/DATASET_CARD.md). Processed training rows are not published because of the corpus licence; [`src/data_prep.py`](src/data_prep.py) rebuilds them.

## Repository layout

```
app/        Streamlit app
src/        pipeline, prompts, fact check, evaluation, data preparation
scripts/    demo launcher, overlap check, score checks, timing
notebooks/  LoRA training (Colab)
data/       golden test and safety inputs
results/    published scores
docs/       dataset card, model card, error analysis, safety cases
review/     review and approval records
tests/      unit tests
```

Saved per-example predictions and rating sheets are kept in a private team bundle; markers can request read-only access through the team leader. The development history (earlier test versions, calibration and audit records) is in [`docs/PROJECT_HISTORY.md`](docs/PROJECT_HISTORY.md).

## Who did what

| Member | Contribution |
|---|---|
| Abdulrahman Alharthi | Project lead, repository, golden-test freeze, adjudication and release; reviewed t001–t025 |
| Yasser Alhajlah | Scoring, overlap checks, error analysis, Hugging Face upload and model card; reviewed t026–t050 |
| Mohammed Alrashdi | Data preparation, LoRA training, GGUF export, safety run, local demo and timings; reviewed t051–t075 |
| Musaad Alqahtani | Safety-case review, results; reviewed t076–t100 |

Tools: Transformers, PEFT, TRL, llama.cpp, Ollama, Streamlit. AI assistants (ChatGPT, Codex, Claude) were used for drafting, coding and review; team members checked all ratings. See [`docs/DEVELOPMENT_PROVENANCE.md`](docs/DEVELOPMENT_PROVENANCE.md).

## Limits

The fact checker compares numbers, dates and codes; it misses lost negation, reversed tone and numbers written as words. Staff must read both texts before acting. The training corpus is short and machine-generated.

## Licence

Code: MIT for the files listed in [`docs/CODE_LICENSE_SCOPE.md`](docs/CODE_LICENSE_SCOPE.md). Team data and adapter: CC BY-NC 4.0. Qwen3: Apache 2.0.
