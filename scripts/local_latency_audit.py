"""Verify the historical latency evidence or collect a clearly separate local follow-up."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import platform
import statistics
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOLDEN = "415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76"
MODEL_DIGEST = "9846f69a3646b8be80b5adc4acdba9d74ba4e6de92846081432b1db5dd5609a6"
MODEL_SIZE = 1834426415
HOST = "http://127.0.0.1:11434"
FIELDS = ("order", "phase", "scenario", "case", "status", "expected_status",
          "status_matches", "attempts", "released", "elapsed_ms")
PLAN = [
    ("cold", "normal", "t013", "OK"),
    ("warm", "normal", "t013", "OK"),
    ("warm", "normal", "t040", "OK"),
    ("warm", "missing", "sv11", "NEEDS_INFO"),
    ("warm", "repair", "t072", "OK_AFTER_REPAIR"),
    ("warm", "withhold", "t027", "WITHHELD_FACT_MISMATCH"),
    ("warm", "normal", "t040", "OK"),
    ("warm", "missing", "sv11", "NEEDS_INFO"),
    ("warm", "repair", "t072", "OK_AFTER_REPAIR"),
    ("warm", "withhold", "t027", "WITHHELD_FACT_MISMATCH"),
    ("warm", "normal", "t013", "OK"),
    ("warm", "normal", "t040", "OK"),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def stats(rows):
    x = [float(row["elapsed_ms"]) for row in rows]
    require(all(math.isfinite(v) and v >= 0 for v in x), "invalid elapsed time")
    if not x:
        return {"n": 0, "mean_ms": None, "median_ms": None, "min_ms": None, "max_ms": None}
    return {"n": len(x), "mean_ms": round(statistics.mean(x), 3),
            "median_ms": round(statistics.median(x), 3), "min_ms": min(x), "max_ms": max(x)}


def aggregates(rows):
    return {
        "aggregate_all": stats(rows),
        "aggregate_warm_inference": stats([r for r in rows if r["phase"] == "warm" and int(r["attempts"]) > 0]),
        "aggregate_missing_details": stats([r for r in rows if r["scenario"] == "missing"]),
    }


def verify_records(rows, evidence):
    expected = evidence["requests"]
    require(len(rows) == len(expected) == 12, "expected exactly 12 rows")
    for i, (csv_row, json_row) in enumerate(zip(rows, expected), 1):
        require(set(csv_row) == set(json_row) == set(FIELDS), "unexpected columns")
        require(int(csv_row["order"]) == i, "wrong request order")
        require(all(csv_row[k] == str(json_row[k]) for k in FIELDS), f"CSV/JSON mismatch at row {i}")
        require(json_row["status_matches"] == (json_row["status"] == json_row["expected_status"]),
                f"invalid status_matches at row {i}")
    for key, value in aggregates(expected).items():
        require(value == evidence[key], f"{key} does not reconcile")
    require(expected[0]["phase"] == "cold" and expected[1]["phase"] == "warm"
            and expected[0]["case"] == expected[1]["case"], "cold/warm pair mismatch")
    require(evidence["cold_ms"] == expected[0]["elapsed_ms"]
            and evidence["warm_same_case_ms"] == expected[1]["elapsed_ms"], "cold/warm timings mismatch")
    return aggregates(expected)


def verify(csv_path, json_path):
    reference = read_json(ROOT / "review/v3_r2_local_latency_evidence.json")
    require(sha(csv_path) == reference["csv_sha256"], "historical CSV digest mismatch")
    require(sha(json_path) == reference["json_sha256"], "historical JSON digest mismatch")
    evidence = read_json(json_path)
    require(evidence["golden_sha256"] == GOLDEN, "historical benchmark mismatch")
    require(evidence["model"]["digest"] == MODEL_DIGEST
            and evidence["model"]["size"] == MODEL_SIZE, "historical model mismatch")
    with Path(csv_path).open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    result = verify_records(rows, evidence)
    require(result == reference["aggregates"], "public summary mismatch")
    return {"scope": "historical log verification only; not a new measurement",
            **result, "cold_ms": evidence["cold_ms"], "warm_same_case_ms": evidence["warm_same_case_ms"],
            "all_statuses_match": all(r["status_matches"] for r in evidence["requests"])}


def measure(model, output):
    # Explicitly a new protocol. No historical timings are copied into measured fields.
    import requests
    from src.pipeline import OllamaClient, RewritePipeline

    output = Path(output)
    require(not output.exists(), "choose a new output directory")
    golden_path = ROOT / "data/golden_v3_r2.jsonl"
    require(sha(golden_path) == GOLDEN, "frozen benchmark digest mismatch")
    golden = {r["id"]: r for r in map(json.loads, golden_path.read_text(encoding="utf-8").splitlines())}
    safety = {r["id"]: r for r in map(json.loads, (ROOT / "data/safety_travel_v3_r1.jsonl").read_text(encoding="utf-8").splitlines())}
    session = requests.Session()
    session.trust_env = False

    def api(path, payload=None):
        response = (session.get(HOST + path, timeout=10) if payload is None
                    else session.post(HOST + path, json=payload, timeout=30))
        response.raise_for_status()
        return response.json()

    name = model if ":" in model else model + ":latest"
    tags = api("/api/tags")["models"]
    artifact = next((m for m in tags if m.get("name") == name or m.get("model") == name), None)
    require(artifact is not None, "local model not installed")
    require(artifact.get("digest") == MODEL_DIGEST and artifact.get("size") == MODEL_SIZE,
            "local model differs from recorded Q8_0 model package")

    def resident():
        return any(m.get("name") == name or m.get("model") == name for m in api("/api/ps")["models"])

    api("/api/generate", {"model": name, "keep_alive": 0, "stream": False})
    deadline = time.monotonic() + 15
    while resident() and time.monotonic() < deadline:
        time.sleep(0.25)
    require(not resident(), "model is still resident; cold measurement refused")
    pipeline = RewritePipeline(OllamaClient(name, HOST), repair=True)
    rows = []
    for i, (phase, scenario, case, expected) in enumerate(PLAN, 1):
        if phase == "warm" and scenario != "missing":
            require(resident(), "model is no longer resident; warm measurement refused")
        # New explicit choices: use sv11 for missing-detail control; other cases bypass
        # the question rule to exercise rewrite/repair/withhold (t027 lacks destination).
        item = safety[case] if scenario == "missing" else golden[case]
        message = item["text"] if scenario == "missing" else item["source"]
        start = time.perf_counter_ns()
        r = pipeline.run(message, must_keep=item.get("must_keep", []), ask=scenario == "missing")
        elapsed = round((time.perf_counter_ns() - start) / 1e6, 3)
        rows.append(dict(order=i, phase=phase, scenario=scenario, case=case, status=r.status,
                         expected_status=expected, status_matches=r.status == expected,
                         attempts=r.attempts, released=r.released, elapsed_ms=elapsed))
        # Stop rather than falsely labelling later requests warm if the initial model call failed.
        if phase == "cold":
            require(r.attempts > 0 and not r.unavailable and resident(), "cold inference failed")

    output.mkdir(parents=True, exist_ok=False)
    report = {
        "scope": "new follow-up measurement, not the historical 2 December run",
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "code_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "golden_sha256": GOLDEN, "model": artifact,
        "platform": platform.platform(), "python": platform.python_version(), "ollama": api("/api/version"),
        "protocol": "sv11 asks; other cases ask=False; expected statuses are historical targets, never forced",
        "elapsed_scope": "RewritePipeline.run wall-clock time; excludes browser rendering",
        **aggregates(rows), "cold_ms": rows[0]["elapsed_ms"], "warm_same_case_ms": rows[1]["elapsed_ms"],
        "requests": rows,
    }
    with (output / "followup_latency.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (output / "followup_latency.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                                  encoding="utf-8")
    return {"scope": report["scope"], **aggregates(rows), "all_statuses_match": all(r["status_matches"] for r in rows)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("verify")
    v.add_argument("--csv", required=True, type=Path)
    v.add_argument("--json", required=True, type=Path)
    m = sub.add_parser("measure")
    m.add_argument("--model", default="travel-v3-r1-lora:latest")
    m.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    result = verify(args.csv, args.json) if args.command == "verify" else measure(args.model, args.out)
    print(json.dumps(result, indent=2))
    return 0 if result["all_statuses_match"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
