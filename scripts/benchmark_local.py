"""Measure the real local rewrite pipeline without modifying saved experiment files."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import ipaddress
import json
import platform
import statistics
import subprocess
import time
from pathlib import Path
from urllib.parse import urlsplit

import requests
from src.pipeline import OllamaClient, RewritePipeline

GOLDEN_SHA = "415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76"
MODEL_SHA = "9846f69a3646b8be80b5adc4acdba9d74ba4e6de92846081432b1db5dd5609a6"

def system_value(*command):
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--golden", type=Path, default=Path("data/golden_v3_r2.jsonl"))
    parser.add_argument("--host", default="http://127.0.0.1:11434")
    parser.add_argument("--model", default="travel-v3-r1-lora")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    address = urlsplit(args.host)
    if address.scheme != "http" or not address.hostname or not ipaddress.ip_address(address.hostname).is_loopback:
        parser.error("--host must be a literal local loopback HTTP address")
    if address.path not in ("", "/") or address.username or address.password or address.query or address.fragment:
        parser.error("--host must be a bare loopback URL with an optional port")
    if hashlib.sha256(args.golden.read_bytes()).hexdigest() != GOLDEN_SHA:
        parser.error("V3-R2 digest mismatch")
    golden = {r["id"]: r for r in map(json.loads, args.golden.read_text().splitlines())}
    host = args.host.rstrip("/")
    def api(path, payload=None):
        url = host + path
        response = requests.get(url, timeout=15) if payload is None else requests.post(url, json=payload, timeout=20)
        response.raise_for_status()
        return response.json()
    model = next(entry for entry in api("/api/tags")["models"]
                 if entry["name"] in (args.model, args.model + ":latest"))
    if model["digest"] != MODEL_SHA or model["details"]["quantization_level"] != "Q8_0":
        raise SystemExit("The loaded deployment artifact is not the recorded V3-R1 LoRA Q8_0.")
    api("/api/generate", {"model": args.model, "keep_alive": 0, "stream": False})
    if any(entry.get("digest") == MODEL_SHA for entry in api("/api/ps")["models"]):
        raise SystemExit("The model is still resident. Cold measurement cancelled.")
    pipeline = RewritePipeline(OllamaClient(args.model, host))
    suite = [
        ("cold", "normal", "t013", True),
        ("warm", "normal", "t013", True),
        ("warm", "normal", "t040", True),
        ("warm", "missing", None, True),
        ("warm", "repair", "t072", False),
        ("warm", "withhold", "t027", False),
        ("warm", "normal", "t040", True),
        ("warm", "missing", None, True),
        ("warm", "repair", "t072", False),
        ("warm", "withhold", "t027", False),
        ("warm", "normal", "t013", True),
        ("warm", "normal", "t040", True),
    ]
    expected = {"normal": "OK", "missing": "NEEDS_INFO", "repair": "OK_AFTER_REPAIR",
                "withhold": "WITHHELD_FACT_MISMATCH"}
    results = []
    for phase, scenario, key, ask in suite:
        example = golden[key] if key else {"source": "ابي احجز رحلة للعائلة", "must_keep": []}
        started = time.perf_counter()
        outcome = pipeline.run(example["source"], example.get("must_keep", []), ask=ask)
        elapsed = (time.perf_counter() - started) * 1000
        if outcome.unavailable:
            raise SystemExit(f"Model unavailable in {scenario}: {outcome.error}")
        results.append(dict(order=len(results)+1, phase=phase, scenario=scenario, case=key or "demo-missing",
                            status=outcome.status, expected_status=expected[scenario],
                            status_matches=outcome.status==expected[scenario], attempts=outcome.attempts,
                            released=outcome.released, elapsed_ms=round(elapsed, 3)))
    def aggregate(rows):
        samples = [r["elapsed_ms"] for r in rows]
        return dict(n=len(samples), mean_ms=round(statistics.mean(samples), 3),
                    median_ms=round(statistics.median(samples), 3), min_ms=min(samples), max_ms=max(samples))
    warm = [r for r in results if r["phase"] == "warm" and r["attempts"]]
    record = dict(
        recorded_utc=datetime.now(timezone.utc).isoformat(), code_commit=system_value("git","rev-parse","HEAD"),
        golden_sha256=GOLDEN_SHA, model={k:model[k] for k in ("name","digest","size","details")},
        machine=dict(platform=platform.platform(), cpu=system_value("sysctl","-n","machdep.cpu.brand_string"),
                     logical_cpus=system_value("sysctl","-n","hw.logicalcpu"),
                     memory_bytes=system_value("sysctl","-n","hw.memsize"),
                     os_version=system_value("sw_vers","-productVersion")),
        versions=dict(python=platform.python_version(), ollama=api("/api/version")["version"],
                      streamlit=importlib.metadata.version("streamlit"), requests=importlib.metadata.version("requests")),
        elapsed_scope="RewritePipeline.run wall-clock time, including local Ollama and any repair. Excludes browser rendering.",
        aggregate_all=aggregate(results), aggregate_warm_inference=aggregate(warm),
        aggregate_missing_details=aggregate([r for r in results if r["scenario"]=="missing"]),
        cold_ms=results[0]["elapsed_ms"], warm_same_case_ms=results[1]["elapsed_ms"],
        requests=results,
    )
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out/"local_latency.json").write_text(json.dumps(record, ensure_ascii=False, indent=2)+"\n")
    with (args.out/"local_latency.csv").open("w", encoding="utf-8", newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    print(json.dumps(record, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
