"""Verify the frozen benchmark and exact local demo artifact before launch."""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

GOLDEN_SHA = "415f40b7e754b006709d13c92a7f1b2eabbacdb03f7cf3e1dec3f40d12f26e76"
MODEL_SHA = "9846f69a3646b8be80b5adc4acdba9d74ba4e6de92846081432b1db5dd5609a6"
MODEL = "travel-v3-r1-lora:latest"
DEFAULT = "http://127.0.0.1:11434"

def local_host(value):
    """Only accept bare IPv4 loopback HTTP endpoints, with an explicit port."""
    try:
        u = urlsplit(value)
        if (u.scheme != "http" or u.hostname != "127.0.0.1"
                or u.netloc != f"127.0.0.1:{u.port}" or not u.port
                or u.path not in ("", "/") or u.query or u.fragment):
            raise ValueError
        return f"http://127.0.0.1:{u.port}"
    except ValueError:
        raise ValueError("Use http://127.0.0.1:PORT (local HTTP only)") from None

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Unexpected redirect from local Ollama")

def verify(host, golden=Path("data/golden_v3_r2.jsonl")):
    host = local_host(host)
    if hashlib.sha256(golden.read_bytes()).hexdigest() != GOLDEN_SHA:
        raise ValueError("Golden benchmark mismatch")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(host + "/api/tags", timeout=5) as response:
        models = json.load(response)["models"]
    if not any(m.get("name") == MODEL and m.get("digest") == MODEL_SHA
               and m.get("size") == 1834426415
               and m.get("details", {}).get("quantization_level") == "Q8_0" for m in models):
        raise ValueError("Recorded travel model not found in local Ollama")
    return host

if __name__ == "__main__":
    try:
        print(verify(sys.argv[1] if len(sys.argv) > 1 else DEFAULT))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        raise SystemExit(str(exc))
