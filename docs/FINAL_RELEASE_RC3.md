# RC3 — local demo evidence and archive closure (3 December 2026)

RC2 is preserved at `419a79648b5fafb38b94d13c1b7d2b33f0c2f4ad`. The supplied archive was opened, CRC checked and the three files independently hashed. The benchmark script matches the exact bytes integrated in PR #18, and both latency logs match the previously accepted digests. This closes the archive-content check; no independent digest recorded at measurement time was found, so the historical creation timestamp is not authenticated.

The member's separate 3 December AppTest log records a healthy app and the recorded model digest, size and Q8_0 format. All three cases returned OK. t013 and t040 retained the listed facts; sv10 retained duration and reference but changed the complaint. This is a real-model result reported in the member log, not a new full benchmark, new latency measurement, or a browser recording. Port 11439 was reported by Mohammed, not captured in the JSON; exact run commit also not captured. The private archive and raw log remain with the team. See [aggregate receipt](../review/v3_r2_rc3_archive_and_demo_evidence.json).

## Local demo

From the repository root, run:

```bash
bash scripts/start_demo.sh "$PWD" http://127.0.0.1:11439
# Defaults to http://127.0.0.1:11434 if omitted.
```

The preflight accepts only a bare IPv4 loopback HTTP endpoint, checks Golden V3-R2 and model digest/size/quantization, bypasses proxy and rejects redirects. The launcher supplies the verified endpoint and tuned-model name to Streamlit and locks the two fields for that launched session. Ordinary direct app startup retains editable defaults. The launcher does not change prompts, checker, inference or historical benchmark source. Offline tests exercise host validation, wrong data/model and the actual app's request routing with simulated HTTP responses. A fresh real Mac launch of this revised launcher and the unedited three-minute screen-and-voice recording remain required.

## Contributions

Mohammed personally confirmed Golden t051–t075, reciprocal t076–t100, 104 Set A rechecks, final adjudication documentation, local evaluation and timing, demo preparation and benchmark script. Training-data preparation, LoRA training/export, GGUF conversion and safety execution remain verified team work; individual attribution is not yet confirmed. Section 10 now states this explicitly. Musaad retains his safety review and results narration. Other member confirmations, Hub access, licence scope, final video, marker access and Blackboard submission remain open.

Report RC3 has six pages and ten required sections; slides and accepted final scores are unchanged. The active submission manifest identifies the team bundle by digest. No private raw evidence is added to GitHub, no retraining, no new full-benchmark inference and no submission is claimed.
