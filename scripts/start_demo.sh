#!/usr/bin/env bash
set -eu
cd "${1:?Pass the project directory}"
python - <<'PY'
import hashlib,json,urllib.request
from pathlib import Path
if hashlib.sha256(Path("data/golden_v3_r2.jsonl").read_bytes()).hexdigest()!="415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76":
    raise SystemExit("Golden benchmark mismatch")
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
with opener.open("http://127.0.0.1:11434/api/tags",timeout=5) as r:
    models=json.load(r)["models"]
if not any(m.get("name")=="travel-v3-r1-lora:latest" and m.get("digest")=="9846f69a3646b8be80b5adc4acdba9d74ba4e6de92846081432b1db5dd5609a6" and m.get("size")==1834426415 and m.get("details",{}).get("quantization_level")=="Q8_0" for m in models):
    raise SystemExit("Recorded travel model not found in local Ollama")
print("Verified Golden V3-R2 and travel-v3-r1-lora:latest. Select this model in the app sidebar; verify connection before recording.")
PY
export D2M_APP_ENGINE=ollama
exec python -m streamlit run app/streamlit_app.py --server.address 127.0.0.1
