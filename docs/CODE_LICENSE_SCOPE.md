# Code licensing scope — limited MIT grant

Approved by the four team members on 3 December 2026. This is a limited grant for the original copyrightable software implementation in the following exact Git blobs, only insofar as the consenting team holds the rights. The standard MIT terms are in [LICENSES/MIT.txt](../LICENSES/MIT.txt). This scope identifies the material licensed, and does not add restrictions to the MIT terms for that material. It is not a repository-wide MIT licence.

| Path | Git blob at RC3 | Project provenance |
|---|---|---|
| `scripts/benchmark_local.py` | `257b18daa91e681765a97046c722597bf29ac4ec` | Mohammed member confirmation; PR18 integrated exact historical file; archive-content receipt in RC3 |
| `scripts/check_final_score_aggregate.py` | `ac3f1f3de7407c943383dd6fc4ca85af9765ef13` | Project-specific score-consistency implementation; leader-directed QA development |
| `scripts/check_training_overlap.py` | `3a3219de6181928af4f9e032bbfa603c6fba09ff` | Yasser member confirmation and README attribution; overlap recheck record |
| `scripts/demo_preflight.py` | `1f157ce314df576e1554822a8130bc11c5c23325` | Leader-directed RC3 local launcher verification; PR19 |
| `scripts/local_latency_audit.py` | `3a6338fa7e921869bda9bc67cf0d82479e58d73b` | Leader-directed historical latency verifier; PR16 |
| `scripts/relink_v3_r2.py` | `de09eb758279fee2229eafe5b41f9c768625ff60` | Yasser member confirmation and README attribution; linkage and replay records |
| `scripts/start_demo.sh` | `986e1844589b925b9f7528562da5f038abcf6976` | Leader-directed RC3 launch configuration; PR18/19 |

Frozen source commit: `6eaed5e88441ef22c9a37ddaf5faffae7c09defb`. Future revisions and additional files are not automatically covered by this decision. The original source files and their Git blobs are unchanged. No new license headers were inserted into executable files.

## Boundaries

- Exclude model weights, adapters, GGUF, model card, training data, golden test, safety inputs, annotations, evaluation outputs, private logs, reports, slides, documentation outside the grant, sample utterances and other data/fixtures embedded in source files.
- Exclude all code not listed above until file-level provenance and rights are confirmed. No claim is made that excluded code is third-party; its status is simply not cleared by this decision.
- Dependencies, third-party APIs, model assets and external code retain their own terms and notices. Importing or calling a library does not relicense it. Do not assume this grant licenses unlisted modules required to run a covered script.
- Existing adapter and team data terms remain CC BY-NC 4.0; base model remains Apache 2.0. Corpus licence statements and upstream generation terms remain unresolved, separately from the code grant.
- MIT allows commercial reuse of the covered original implementation; it does not give permission to commercialize separately restricted model/data assets.

## Evidence and limitations

The review used actual source text, source-reference and licence indicator checks, import inspection, project records and Git commit history, plus explicit four-member consent. The attribution and consent are team statements, not independently certified legal title. AI-assisted development is documented; no assertion is made that every generated line is copyrightable. No exhaustive similarity search or external legal clearance was performed. Where rights are absent or uncertain, no grant is made. See [approval record](../review/code_mit_approval_2026-12-03.json). This is a conservative initial scope, not an exhaustive clearance of every source file.
