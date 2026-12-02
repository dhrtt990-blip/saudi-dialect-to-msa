"""The overlap re-check must find planted golden texts, and nothing in unrelated rows."""
from __future__ import annotations

import json
from pathlib import Path

from scripts.check_training_overlap import check, normalise

ROOT = Path(__file__).resolve().parents[1]
GOLDEN = ROOT / "data" / "golden_v3_r2.jsonl"


def _row(message: str, answer: str) -> dict:
    return {"messages": [{"role": "system", "content": "prompt"}, {"role": "user", "content": message},
                         {"role": "assistant", "content": answer}], "meta": {"source": "test"}}


def _write(path: Path, rows: list[dict]) -> str:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    return str(path)


UNRELATED = [
    _row("القطة نايمة فوق السجادة الحمرا من الصبح", "القطة نائمة فوق السجادة الحمراء منذ الصباح"),
    _row("الولد يلعب كورة ورا البيت مع اخوانه", "يلعب الولد كرة القدم خلف المنزل مع إخوته"),
]


def test_unrelated_rows_are_not_flagged(tmp_path):
    result = check(GOLDEN, [_write(tmp_path / "train.jsonl", UNRELATED)])
    assert result["training_rows"] == 2 and result["golden_rows"] == 100
    assert result["project_filter_hits"] == 0
    assert not any(result["independent_check"]["rows_flagged"].values())
    assert result["independent_check"]["max_coverage"] < 0.6


def test_planted_golden_texts_are_found_by_both_checks(tmp_path):
    golden = [json.loads(line) for line in GOLDEN.read_text(encoding="utf-8").splitlines() if line.strip()]
    planted = [
        _row(golden[3]["source"], "نص آخر لا علاقة له"),                                # an exact copy
        _row("رسالة أخرى", "يا هلا " + golden[7]["reference"] + " وشكرا"),               # a copy inside a longer text
        _row(golden[11]["source"].replace("ا", "أ", 1) + "!", "جواب"),                   # a trivially edited copy
        _row(golden[15]["source"].replace(" ", ""), "جواب آخر"),                          # a copy with its spaces removed
    ]
    result = check(GOLDEN, [_write(tmp_path / "val.jsonl", UNRELATED + planted)])
    flagged = result["independent_check"]["rows_flagged"]
    assert result["project_filter_hits"] == 4
    assert flagged["contained"] == 4 and flagged["exact"] == 3 and flagged["shared_content"] == 3
    assert result["independent_check"]["max_jaccard"] == 1.0


def test_normalisation_makes_trivial_edits_equal():
    assert normalise("أَهْلاً، بِكُم ١٢٣!") == normalise("اهلا بكم 123")


def test_the_recorded_recheck_names_this_script():
    """If the script changes, run the re-check again and update the record."""
    import hashlib

    record = json.loads((ROOT / "review" / "v3_r2_training_overlap_recheck.json").read_text(encoding="utf-8"))
    script = ROOT / record["second_check"]["script"]
    assert hashlib.sha256(script.read_bytes()).hexdigest() == record["second_check"]["script_sha256"]
    prep = json.loads((ROOT / record["rebuild"]["recorded_in"]).read_text(encoding="utf-8"))
    for name in ("against_v3_r1", "against_v3_r2"):
        rebuilt = record["rebuild"][name]
        assert (rebuilt["train_sha256"], rebuilt["val_sha256"]) == (prep["train_sha256"], prep["val_sha256"])
        assert (rebuilt["train_rows"], rebuilt["val_rows"]) == (prep["train"], prep["val"])
        assert rebuilt["removed_for_golden_overlap"] == prep["removed_for_golden_overlap"]
        assert rebuilt["overlap_remaining_after_filter"] == 0
        assert not any(record["second_check"][name]["rows_flagged"].values())
    assert record["corpus_file"]["sha256"] == prep["corpus_file_sha256"]
    assert record["rebuild"]["against_v3_r1"]["golden_sha256"] == prep["golden_sha256"]
