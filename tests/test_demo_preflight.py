"""Offline launcher checks; no new model inference."""
import io
import json
from pathlib import Path

import pytest
from scripts import demo_preflight as preflight

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize("host", ["http://127.0.0.1:11434", "http://127.0.0.1:11439/"])
def test_valid_local_ports(host):
    assert preflight.local_host(host) == host.rstrip("/")

@pytest.mark.parametrize("host", ["http://example.org:11439", "https://127.0.0.1:11439", "http://127.0.0.1:11439/api", "http://user@127.0.0.1:11439", "http://127.0.0.1:0", "http://127.0.0.1:65536"])
def test_reject_nonlocal_or_invalid(host):
    with pytest.raises(ValueError):
        preflight.local_host(host)

def test_preflight_uses_selected_port_and_model(monkeypatch):
    model = dict(name=preflight.MODEL, digest=preflight.MODEL_SHA, size=1834426415,
                 details={"quantization_level": "Q8_0"})
    seen = []
    class Opener:
        def open(self, url, timeout):
            seen.append(url)
            return io.BytesIO(json.dumps({"models": [model]}).encode())
    monkeypatch.setattr(preflight.urllib.request, "build_opener", lambda *a: Opener())
    assert preflight.verify("http://127.0.0.1:11439", ROOT / "data/golden_v3_r2.jsonl") == "http://127.0.0.1:11439"
    assert seen == ["http://127.0.0.1:11439/api/tags"]
    model["digest"] = "wrong"
    with pytest.raises(ValueError, match="Recorded travel model"):
        preflight.verify("http://127.0.0.1:11439", ROOT / "data/golden_v3_r2.jsonl")

def test_bad_golden_before_network(monkeypatch, tmp_path):
    path = tmp_path / "bad.jsonl"
    path.write_text("{}")
    monkeypatch.setattr(preflight.urllib.request, "build_opener", lambda *a: pytest.fail("network called"))
    with pytest.raises(ValueError, match="Golden benchmark"):
        preflight.verify("http://127.0.0.1:11439", path)

def test_app_availability_and_generation_use_verified_endpoint(monkeypatch):
    from streamlit.testing.v1 import AppTest
    import requests
    host = "http://127.0.0.1:11439"
    monkeypatch.setenv("D2M_APP_ENGINE", "ollama")
    monkeypatch.setenv("D2M_OLLAMA_HOST", host)
    monkeypatch.setenv("D2M_TUNED_MODEL", preflight.MODEL)
    seen = []
    class Response:
        status_code = 200
        def __init__(self, payload):
            self.payload = payload
        def json(self):
            return self.payload
    def get(url, **kwargs):
        seen.append(url)
        return Response({"models": [{"name": preflight.MODEL}]})
    def post(url, json, **kwargs):
        seen.append(url)
        assert json["model"] == preflight.MODEL
        return Response({"message": {"content": "نريد حجز باقة شهر عسل إلى المالديف 7 ليالٍ، والسفر يوم 3/1/2027."}})
    monkeypatch.setattr(requests, "get", get)
    monkeypatch.setattr(requests, "post", post)
    at = AppTest.from_file(str(ROOT / "app/streamlit_app.py")).run()
    assert not at.exception
    assert at.sidebar.text_input[0].value == host
    assert at.sidebar.text_input[1].value == preflight.MODEL
    at.text_area[0].set_value("نبي نحجز باقة شهر عسل للمالديف 7 ليالي، السفر يوم 3/1/2027")
    at.button[0].click().run()
    assert not at.exception
    assert host + "/api/chat" in seen
    assert host + "/api/tags" in seen
    assert all(url.startswith(host + "/") for url in seen)
