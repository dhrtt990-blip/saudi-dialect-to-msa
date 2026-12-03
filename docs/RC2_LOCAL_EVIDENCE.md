# RC2 local evidence integration — 3 December 2026

Mohammed supplied the measurement source and recording plan. The exact received benchmark script is `scripts/benchmark_local.py` (SHA-256 `9e5ac7cea1e7cc6a797b5d474551ce8b763a40b74af297b65f2dce3f89e82fc8`). The member reports recovering it from the 2 December archive; independent access to that archive is still pending. The recorded invocation in LOCAL_EXECUTION_V3_R2.md and the submitted guide agree. The script's case order matches all 12 historical rows. Its ask arguments are explicit: normal and missing true, repair and withhold false; the missing input is "ابي احجز رحلة للعائلة". Saved CSV and JSON remain unchanged. The offline mock smoke check checks request order, schema and control flow, not model output or timing. See [evidence record](../review/v3_r2_benchmark_source_receipt_2026-12-03.json).

The exact received historical candidate is preserved, not rewritten and not described as an independently authenticated archive. It permits overwriting existing outputs; always use a new empty directory. Historical warm labels are the planned suite phase; the script checks initial unloading, not model residency before every warm request. No historical number was changed. For separately labelled follow-up timing, use the existing `scripts/local_latency_audit.py measure`.

```bash
# Repository root; real recorded model installed on local Mac only
out="$(mktemp -d)"
PYTHONPATH=. python scripts/benchmark_local.py --host http://127.0.0.1:11434 --model travel-v3-r1-lora --golden data/golden_v3_r2.jsonl --out "$out"
# Or verify existing logs without inference:
python -m scripts.local_latency_audit verify --csv /path/to/local_latency.csv --json /path/to/local_latency.json
```

The received startup script was adapted to use explicit checks (not assert), bypass proxy for the preflight and verify package size. It does not change the app defaults. Run `bash scripts/start_demo.sh "$PWD"` from the root; select `travel-v3-r1-lora:latest` in the Streamlit sidebar, verify the host and connection, and record the actual model output. This is not proof of a completed Mac run. Rehearse t013, t040 and sv10; if the failure does not recur, use a different actual observed failure. No canned output or internal cuts in the local demo.

Open: independent original archive provenance (or explicit unavailability), real Mac launch evidence, unedited three-minute local recording, full contribution confirmation, Yasser Hub/access, Musaad safety review and results voice, leader final approval. The frozen RC1 commit and all evaluation data/results remain intact.


**RC3 update (3 December):** supplied archive contents verified against prior digests; no contemporaneous script digest. The member's separate three-case AppTest log was reviewed; port 11439 was reported by the member, not recorded in the log. New configurable local launcher aligns preflight and application endpoint and model. No fresh full-benchmark inference or new timing, no completed video. Individual contributions are limited to confirmed roles; training and safety execution remain team-level pending clarification. See [current RC3 status](FINAL_RELEASE_RC3.md).
