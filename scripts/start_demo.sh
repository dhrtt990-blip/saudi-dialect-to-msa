#!/usr/bin/env bash
set -eu
cd "${1:?Pass the project directory}"
host="$(python -m scripts.demo_preflight "${2:-http://127.0.0.1:11434}")"
export D2M_APP_ENGINE=ollama
export D2M_OLLAMA_HOST="$host"
export D2M_TUNED_MODEL=travel-v3-r1-lora:latest
export NO_PROXY="127.0.0.1,localhost,${NO_PROXY:-}"
export no_proxy="$NO_PROXY"
printf 'Verified Golden V3-R2 and %s at %s. Confirm connection before recording.\n' "$D2M_TUNED_MODEL" "$D2M_OLLAMA_HOST"
exec python -m streamlit run app/streamlit_app.py --server.address 127.0.0.1
