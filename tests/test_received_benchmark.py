"""Offline checks: no real model or historical latency measurement."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from scripts import benchmark_local as benchmark

ROOT = Path(__file__).resolve().parents[1]
HISTORICAL_SHA = "9e5ac7cea1e7cc6a797b5d474551ce8b763a40b74af297b65f2dce3f89e82fc8"

def test_member_supplied_source_identity():
    assert hashlib.sha256((ROOT / "scripts/benchmark_local.py").read_bytes()).hexdigest() == HISTORICAL_SHA

def test_launch_shell_syntax():
    subprocess.run(["bash", "-n", str(ROOT / "scripts/start_demo.sh")], check=True)

def test_historical_suite_mock(monkeypatch, tmp_path):
    calls = []
    expected = ["OK", "OK", "OK", "NEEDS_INFO", "OK_AFTER_REPAIR", "WITHHELD_FACT_MISMATCH",
                "OK", "NEEDS_INFO", "OK_AFTER_REPAIR", "WITHHELD_FACT_MISMATCH", "OK", "OK"]
    model = dict(name="travel-v3-r1-lora:latest", digest=benchmark.MODEL_SHA, size=1834426415,
                 details={"quantization_level": "Q8_0"})
    class Response:
        def __init__(self, value):
            self.value = value
        def raise_for_status(self):
            pass
        def json(self):
            return self.value
    def get(url, **kwargs):
        if url.endswith("/api/tags"):
            return Response({"models": [model]})
        if url.endswith("/api/ps"):
            return Response({"models": []})
        if url.endswith("/api/version"):
            return Response({"version": "mock"})
        raise AssertionError(url)
    class Pipeline:
        def __init__(self, client):
            pass
        def run(self, text, must_keep, ask):
            status = expected[len(calls)]
            calls.append((text, ask))
            attempts = 0 if status == "NEEDS_INFO" else 2 if status in ("OK_AFTER_REPAIR", "WITHHELD_FACT_MISMATCH") else 1
            return SimpleNamespace(status=status, attempts=attempts, released=status.startswith("OK"),
                                   unavailable=False, error=None)
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(benchmark, "OllamaClient", lambda *a: None)
    monkeypatch.setattr(benchmark, "RewritePipeline", Pipeline)
    monkeypatch.setattr(benchmark.requests, "get", get)
    monkeypatch.setattr(benchmark.requests, "post", lambda *a, **k: Response({}))
    monkeypatch.setattr(benchmark, "system_value", lambda *a: "mock")
    monkeypatch.setattr(benchmark.importlib.metadata, "version", lambda *a: "mock")
    monkeypatch.setattr(sys, "argv", ["benchmark_local.py", "--out", str(tmp_path)])
    benchmark.main()
    rows = json.loads((tmp_path / "local_latency.json").read_text())["requests"]
    assert [r["case"] for r in rows] == ["t013", "t013", "t040", "demo-missing", "t072", "t027", "t040", "demo-missing", "t072", "t027", "t013", "t040"]
    assert [r["status"] for r in rows] == expected
    assert [ask for _, ask in calls] == [True, True, True, True, False, False, True, True, False, False, True, True]
    assert calls[3][0] == calls[7][0] == "ابي احجز رحلة للعائلة"
    assert all(r["status_matches"] for r in rows)
    with (tmp_path / "local_latency.csv").open() as handle:
        assert len(list(csv.DictReader(handle))) == 12

def test_wrong_benchmark_rejected_before_network(monkeypatch, tmp_path):
    bad = tmp_path / "wrong.jsonl"
    bad.write_text("{}\n")
    monkeypatch.setattr(benchmark.requests, "get", lambda *a, **k: pytest.fail("network called"))
    monkeypatch.setattr(sys, "argv", ["benchmark_local.py", "--golden", str(bad), "--out", str(tmp_path / "out")])
    with pytest.raises(SystemExit):
        benchmark.main()
