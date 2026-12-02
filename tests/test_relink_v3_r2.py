"""Scoring V3-R1 predictions on V3-R2: the checks that allow it, and what is carried over."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

from src.common import read_jsonl
from src.evaluate import judgment_key

ROOT = Path(__file__).resolve().parents[1]
PRIVATE_RUN = ROOT / "results/v3_r1"


def load_relink():
    spec = importlib.util.spec_from_file_location("relink_v3_r2", ROOT / "scripts/relink_v3_r2.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


relink = load_relink()


@pytest.fixture(scope="module")
def benchmarks(historical_snapshot):
    old = (historical_snapshot / "data/golden_v3_r1_candidate.jsonl").read_bytes()
    new_path = ROOT / "data/golden_v3_r2.jsonl"
    release = json.loads((ROOT / "review/v3_r2_release.json").read_text(encoding="utf-8"))
    return (relink.rows_from_bytes(old), hashlib.sha256(old).hexdigest(), read_jsonl(new_path),
            hashlib.sha256(new_path.read_bytes()).hexdigest(), release)


def test_v3_r2_keeps_everything_the_systems_and_checks_read(benchmarks):
    report = relink.compare_benchmarks(*benchmarks)
    assert report["fields_that_differ"] == ["key_facts"] and report["fields_only_in_v3_r1"] == ["drafted_by"]
    assert (report["rows_with_reworded_labels"], report["labels_reworded"], report["key_fact_labels"]) == (96, 274, 335)
    assert all(report["rows_identical_by_field"][field] == 100 for field in ("source", "reference", "must_keep", "missing"))
    assert all(digest["v3_r1"] == digest["v3_r2"] for digest in report["content_digests"].values())


@pytest.mark.parametrize("field,value", [("source", "رسالة أخرى"), ("must_keep", ["99"]), ("missing", ["date"]), ("reference", "مرجع آخر")])
def test_a_change_outside_the_labels_is_refused(benchmarks, field, value):
    r1, r1_sha, r2, r2_sha, release = benchmarks
    changed = copy.deepcopy(r2)
    changed[0][field] = value
    with pytest.raises(relink.LinkError):
        relink.compare_benchmarks(r1, r1_sha, changed, r2_sha, release)


def test_a_label_added_or_removed_is_refused(benchmarks):
    r1, r1_sha, r2, r2_sha, release = benchmarks
    changed = copy.deepcopy(r2)
    changed[0]["key_facts"] = changed[0]["key_facts"] + ["معلومة إضافية"]
    with pytest.raises(relink.LinkError):
        relink.compare_benchmarks(r1, r1_sha, changed, r2_sha, release)


def toy():
    r1 = {"t001": {"id": "t001", "key_facts": ["تذكرتان", "جدة"]}, "t002": {"id": "t002", "key_facts": ["الأحد"]}}
    r2 = {"t001": {"id": "t001", "key_facts": ["عدد التذاكر اثنتان", "جدة"]}, "t002": {"id": "t002", "key_facts": ["الأحد"]}}
    first = [{"id": "t001", "output": "أريد حجز تذكرتين إلى جدة.", "released": True, "status": "MODEL_ONLY"},
             {"id": "t002", "output": "أريد السفر يوم الأحد.", "released": True, "status": "MODEL_ONLY"}]
    held = [{"id": "t001", "output": None, "candidate": "أريد حجز تذكرة إلى جدة.", "released": False, "status": "WITHHELD_FACT_MISMATCH"},
            {"id": "t002", "output": "أريد السفر يوم الأحد.", "released": True, "status": "OK"}]
    return r1, r2, {"baseline": first, "tuned": copy.deepcopy(first), "full": held}


def test_keys_follow_the_labels_and_the_ratings_stay_as_written():
    r1, r2, predictions = toy()
    mapping = relink.build_key_map(r1, r2, predictions)
    assert len(mapping) == 3  # the two systems that gave the same text share one row; the withheld rewrite has its own
    sheet = []
    for old, entry in mapping.items():
        sheet.append({"key": old, "source": "", "reference": "", "key_facts": "", "output": entry["text"], "rater_a": "ok",
                      "rater_b": "meaning_changed" if "تذكرة " in entry["text"] else "ok", "final": "",
                      "facts_lost_a": "1" if "تذكرة " in entry["text"] else "0", "facts_lost_b": "0",
                      "facts_lost_final": "", "auto_dialect_wrong": ""})
    rows = {row["v3_r1_key"]: row for row in relink.relink_judgments(sheet, mapping, r1, r2)}
    for original in sheet:
        row, entry = rows[original["key"]], mapping[original["key"]]
        assert row["key"] == judgment_key(entry["id"], entry["text"], r2[entry["id"]]["key_facts"])
        assert all(row[column] == original[column] for column in ("rater_a", "rater_b", "final", "facts_lost_a", "facts_lost_b", "facts_lost_final"))
    unchanged = next(row for row in rows.values() if row["key_facts"] == "1. الأحد")
    assert unchanged["key"] == unchanged["v3_r1_key"] and unchanged["recheck"] == ""
    marked = next(row for row in rows.values() if row["facts_lost_a"] == "1")
    assert marked["reworded_facts"] == "1" and marked["recheck"] == relink.RECHECK[1]
    assert "تذكرتان  →  عدد التذاكر اثنتان" in marked["reworded_from_to"]
    blind = relink.blind_recheck_rows(list(rows.values()), "a")
    assert {tuple(row) for row in blind} == {("recheck", "key", "source", "reference", "key_facts", "reworded_from_to", "output",
                                              "rater_a", "facts_lost_a", "facts_lost_a_v3_r2")}
    assert len(blind) == 2 and all(row["facts_lost_a_v3_r2"] == "" for row in blind)


def toy_ratings():
    r1, r2, predictions = toy()
    mapping = relink.build_key_map(r1, r2, predictions)
    sheet = [{"key": old, "source": "", "reference": "", "key_facts": "", "output": entry["text"], "rater_a": "ok", "rater_b": "ok",
              "final": "", "facts_lost_a": "1" if "تذكرة " in entry["text"] else "0", "facts_lost_b": "0", "facts_lost_final": "",
              "auto_dialect_wrong": ""} for old, entry in mapping.items()]
    rows = relink.relink_judgments(sheet, mapping, r1, r2)
    labels = {entry["v3_r2_key"]: len(r2[entry["id"]]["key_facts"]) for entry in mapping.values()}
    return rows, relink.reworded_by_key(mapping, r1, r2), labels


def test_a_rater_sheet_shows_only_what_that_set_marked():
    rows, _, _ = toy_ratings()
    marked = next(row for row in rows if row["facts_lost_a"] == "1")
    own_a = next(row for row in relink.blind_recheck_rows(rows, "a") if row["key"] == marked["key"])
    own_b = next(row for row in relink.blind_recheck_rows(rows, "b") if row["key"] == marked["key"])
    assert marked["recheck"] == relink.RECHECK[1]            # the coordinator's sheet knows that a marked fact was reworded
    assert own_a["recheck"] == relink.OWN_RECHECK[1]
    assert own_b["recheck"] == relink.OWN_RECHECK[3]         # set B marked nothing, and its sheet must not reveal set A's mark
    assert not any("rater_a" in column or "lost_a" in column for column in own_b)


def test_ratings_are_complete_only_when_everything_is_settled():
    rows, reworded, labels = toy_ratings()
    status = lambda sheet, word_list=frozenset(): relink.rating_status(sheet, "sheet.csv", "0" * 64, reworded, labels, set(word_list))  # noqa: E731
    carried = status(rows)
    assert not carried["complete"] and carried["rechecked_by_rater"] == {"a": 0, "b": 0, "needed": 2}
    assert carried["open_rows"] == {"verdicts": 0, "lost_fact_marks": 1, "rewrites": 1}

    settled = [{**row, "recheck_a_done": "yes", "recheck_b_done": "yes", "facts_lost_final": "1" if row["facts_lost_a"] == "1" else ""}
               for row in rows]
    assert status(settled)["complete"]
    # Which rows need the re-check comes from the two files, so emptying the sheet's own column changes nothing.
    assert not status([{**row, "recheck": "", "recheck_a_done": "", "recheck_b_done": ""} for row in settled])["complete"]
    assert not status([{**row, "recheck_b_done": ""} for row in settled])["complete"]
    assert not status([{**row, "rater_b": ""} for row in settled])["complete"]
    assert not status([{**row, "facts_lost_a": "", "facts_lost_b": ""} for row in settled])["complete"]
    # A word-list conflict stays open for as long as the scoring reports it, whatever the sheet's own cell says.
    undecided = status([{**row, "auto_dialect_wrong": "no"} for row in settled], word_list={settled[0]["key"]})
    assert not undecided["complete"] and undecided["word_list_decisions_open"] == 1

    # `final` and `facts_lost_final` settle a disagreement. On an agreement only the guideline's word-list case passes.
    agreed = {**settled[0], "rater_a": "ok", "rater_b": "OK", "facts_lost_a": "0", "facts_lost_b": "0", "final": "", "facts_lost_final": ""}
    key, overruling = agreed["key"], relink.cells_overruling_an_agreement
    assert overruling([agreed], set()) == [] and overruling([{**agreed, "rater_b": "dialect_left", "final": "ok"}], set()) == []
    assert overruling([{**agreed, "final": "meaning_changed"}], {key}) == [key]
    assert overruling([{**agreed, "final": "dialect_left"}], set()) == [key]
    assert overruling([{**agreed, "final": "dialect_left"}], {key}) == []
    assert overruling([{**agreed, "facts_lost_final": "1"}], {key}) == [key]
    assert overruling([{**agreed, "facts_lost_b": "1", "facts_lost_final": "1"}], set()) == []


def test_the_automatic_scoring_is_compared_without_what_the_raters_found():
    row = {"id": "t1", "status": "OK", "repaired": False, "released": True, "fact_error": False, "auto_pass": True, "chrf": 0.5,
           "output": "نص", "detail": {"dialect_words": []}, "candidate": None, "errors": []}
    score = {**dict.fromkeys(relink.AUTOMATIC_SCORES, 1), "per_example": [row]}
    unrated = {"scores": {system: copy.deepcopy(score) for system in relink.SYSTEMS},
               "meta": {"needs": {"asked": 1}, "guessing": {"full": {"added_fact": 0, "content_added": None}}}}
    rated = copy.deepcopy(unrated)
    for system in relink.SYSTEMS:
        rated["scores"][system]["per_example"][0]["errors"] = ["dialect_left", "key_fact_lost"]  # found by the raters, not by the checks
    rated["meta"]["guessing"]["full"]["content_added"] = 0
    assert relink.all_identical(relink.compare_automatic(rated, unrated))
    rated["scores"]["tuned"]["per_example"][0]["detail"] = {"dialect_words": ["وش"]}  # now it is the word list that found it
    checks = relink.compare_automatic(rated, unrated)
    assert not relink.all_identical(checks) and checks["scores_and_rows_identical"] == {"baseline": True, "tuned": False, "full": True}
    rated = copy.deepcopy(unrated)
    rated["scores"]["full"]["auto_pass"] = 2
    assert not relink.all_identical(relink.compare_automatic(rated, unrated))


def test_lost_fact_cells_are_compared_as_sets_of_numbers():
    differ = lambda a, b: relink.facts_differ({"facts_lost_a": a, "facts_lost_b": b})  # noqa: E731
    assert not differ("1,3", "3, 1") and not differ("2", " 2 ") and not differ("0", "0") and not differ("1 3", "1،3")
    assert differ("1", "1,3") and differ("0", "2")
    assert differ("0", "")  # an empty cell is no answer, so it never agrees with "nothing lost"


def test_a_rating_sheet_for_other_texts_is_refused():
    r1, r2, predictions = toy()
    mapping = relink.build_key_map(r1, r2, predictions)
    with pytest.raises(relink.LinkError):
        relink.relink_judgments([{"key": "junknownkey00", "output": "نص آخر"}], mapping, r1, r2)


def test_two_runs_are_compared_message_by_message():
    _, _, predictions = toy()
    again = copy.deepcopy(predictions)
    again["tuned"][1]["output"] = "أريد السفر يوم الاثنين."
    report = relink.compare_runs(predictions, again)
    assert report["baseline"]["identical_record"] == 2 and report["full"]["identical_judged_text"] == 2
    assert report["tuned"]["identical_output"] == 1 and report["tuned"]["same_release_decision"] == 2
    assert not relink.runs_agree(report)


def test_two_runs_agree_when_only_extra_fields_differ():
    _, _, predictions = toy()
    again = copy.deepcopy(predictions)
    for row in again["full"]:
        row["attempts"] = 1  # a later version of the code may write other fields
    report = relink.compare_runs(predictions, again)
    assert report["full"]["identical_record"] == 0 and report["full"]["identical_judged_text"] == 2
    assert relink.runs_agree(report)


@pytest.mark.skipif(not (PRIVATE_RUN / "predictions_baseline.jsonl").is_file(), reason="the per-example files of the run are not in this checkout")
def test_the_saved_run_scores_the_same_on_v3_r2(tmp_path):
    sheet = PRIVATE_RUN / "judgments_2026-11-28.csv"
    arguments = ["--predictions", str(PRIVATE_RUN), "--r1-metrics", str(PRIVATE_RUN / "metrics.json"),
                 "--out", str(tmp_path / "v3_r2"), "--public-root", str(tmp_path)]
    assert relink.main(arguments + (["--judgments", str(sheet)] if sheet.is_file() else [])) == 0
    linkage = json.loads((tmp_path / "review/v3_r2_linkage.json").read_text(encoding="utf-8"))
    summary = json.loads((tmp_path / "results/public_v3_r2_summary.json").read_text(encoding="utf-8"))
    assert linkage["rating_keys"] == {"rated_texts": 206, "distinct_v3_r2_keys": 206, "keys_unchanged": 8}
    assert [summary["systems"][name]["auto_pass"] for name in ("baseline", "tuned", "full")] == [82, 88, 89]
    assert summary["targets"]["T4"]["status"] == "met" and summary["targets"]["T1"]["status"] == "pending_human_judgments"
    for system in ("baseline", "tuned", "full"):
        assert (tmp_path / "v3_r2" / f"predictions_{system}.jsonl").read_bytes() == (PRIVATE_RUN / f"predictions_{system}.jsonl").read_bytes()
