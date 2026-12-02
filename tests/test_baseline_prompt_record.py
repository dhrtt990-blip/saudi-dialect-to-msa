"""The record of how the baseline prompt was chosen must describe the prompt the code builds."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scripts.check_training_overlap import check
from src.prompts import BASELINE_REQUEST, BASELINE_SYSTEM_PROMPT, FEW_SHOT_EXAMPLES, build_baseline_messages

ROOT = Path(__file__).resolve().parents[1]
RECORD = json.loads((ROOT / "review" / "baseline_prompt_choice.json").read_text(encoding="utf-8"))


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def test_the_record_names_the_prompt_the_code_builds():
    code = RECORD["in_the_code"]
    assert code["baseline_system_prompt_sha256"] == _sha(BASELINE_SYSTEM_PROMPT)
    assert code["baseline_request_sha256"] == _sha(BASELINE_REQUEST)
    messages = build_baseline_messages("نص")
    assert messages[0] == {"role": "system", "content": BASELINE_SYSTEM_PROMPT}
    assert all(m["content"].startswith(BASELINE_REQUEST) for m in messages if m["role"] == "user")
    assert code["worked_examples"] == {"pairs_in_file": len(FEW_SHOT_EXAMPLES),
                                       "used_by_the_baseline": sum(m["role"] == "assistant" for m in messages)}
    # The record says the file is the one of the training commit; an edit to it must show up here.
    data = (ROOT / "src" / "prompts.py").read_bytes().replace(b"\r\n", b"\n")
    assert code["git_blob"] == hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    comparison = RECORD["validation_comparison"]
    assert sum(comparison["sample_by_source"].values()) == comparison["sample"]
    passes = {name: variant["passes_automatic_checks"] for name, variant in comparison["variants"].items()}
    assert max(passes, key=passes.get) == RECORD["chosen"]
    historical = json.loads((ROOT / "results" / "public_summary.json").read_text(encoding="utf-8"))
    assert historical["automatic_pass"]["baseline"] == RECORD["historical_golden_v2_2"]["automatic_passes_variant_c"]


def test_no_worked_example_is_in_the_golden_test(tmp_path):
    rows = [{"messages": [{"role": "system", "content": "prompt"}, {"role": "user", "content": source},
                          {"role": "assistant", "content": target}], "meta": {"source": "worked example"}}
            for source, target in FEW_SHOT_EXAMPLES]
    path = tmp_path / "worked_examples.jsonl"
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    result = check(ROOT / "data" / "golden_v3_r2.jsonl", [str(path)])
    recorded = RECORD["worked_examples_against_v3_r2"]
    assert result["golden_sha256"] == recorded["golden_sha256"] and result["training_rows"] == len(FEW_SHOT_EXAMPLES)
    assert result["project_filter_hits"] == recorded["project_filter_hits"] == 0
    assert sum(result["independent_check"]["rows_flagged"].values()) == recorded["second_check_rows_flagged"] == 0
    assert result["independent_check"]["max_jaccard"] == recorded["max_jaccard"]
    assert result["independent_check"]["max_coverage"] == recorded["max_coverage"]
