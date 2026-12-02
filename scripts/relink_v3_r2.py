"""Score the saved predictions on the V3-R2 golden test, after proving that nothing a system reads changed.

V3-R2 rewords key-fact labels. Its messages, references, protected facts and missing-detail labels are those
of V3-R1, the file the three systems ran on. This script checks that, maps every rating key from the V3-R1
labels to the V3-R2 labels, and scores the same prediction files against V3-R2 with the functions of
src/evaluate.py. It edits no prediction file and no run record, and it writes no verdict of its own: ratings
are carried over by key and marked for re-checking wherever a label was reworded.

    python scripts/relink_v3_r2.py                      # the checks that need no private file
    python scripts/relink_v3_r2.py --predictions results/v3_r1 \
        --judgments results/v3_r1/judgments_2026-11-28.csv --r1-metrics results/v3_r1/metrics.json --out results/v3_r2
    python scripts/relink_v3_r2.py --predictions results/v3_r1 --compare results/v3_r2_rerun
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.common import read_jsonl, sha256_file  # noqa: E402
from src.evaluate import (  # noqa: E402
    AUTO_ERRORS, HUMAN_ERRORS, JUDGMENT_COLUMNS, SYSTEMS, count_transitions, judgment_key, load_judgments, rater_agreement,
    render_markdown, score_checker, score_deployed, score_guessing, score_needs, score_system, texts_to_judge,
)

R1_COMMIT = "bb4b3e358969bceae47fc6369d8a46c31115abaa"
R1_PATH = "data/golden_v3_r1_candidate.jsonl"
R2_PATH = "data/golden_v3_r2.jsonl"
RELEASE_RECORD = "review/v3_r2_release.json"
R1_PUBLIC_SUMMARY = "results/public_v3_r1_summary.json"
# A model sees the message; the pipeline also gets the protected facts.
READ_BY_SYSTEMS = ("source", "must_keep")
# The automatic checks, the missing-detail rule and the training-overlap filter read these.
READ_BY_CHECKS = ("source", "reference", "must_keep", "missing")
ONLY_LABELS_MAY_DIFFER = {"key_facts"}
DROPPED_IN_R2 = {"drafted_by"}
RECHECK = {
    1: "1 a marked fact was reworded",
    2: "2 a fact is marked, another label was reworded",
    3: "3 labels reworded, no fact marked",
}
# On a rater set's own sheet the class comes from that set's marks alone, so it says nothing about the other set.
OWN_RECHECK = {
    1: "1 a fact you marked was reworded",
    2: "2 you marked a fact, another label was reworded",
    3: "3 labels reworded, you marked no fact",
}
# `recheck_a_done` and `recheck_b_done` are written when a rater has re-read a row under the V3-R2 labels.
EXTRA_COLUMNS = ["v3_r1_key", "reworded_facts", "recheck", "reworded_from_to", "recheck_a_done", "recheck_b_done"]


class LinkError(Exception):
    """A check that must hold before V3-R1 predictions may be scored on V3-R2 did not hold."""


def need(condition: bool, message: str) -> None:
    if not condition:
        raise LinkError(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rows_from_bytes(data: bytes) -> list[dict]:
    return [json.loads(line) for line in data.decode("utf-8").splitlines() if line.strip()]


def load_r1(path: str | None) -> tuple[list[dict], str]:
    """V3-R1 was removed from the checkout; without a path it is read from the commit that still holds it."""
    if path:
        data = Path(path).read_bytes()
    else:
        try:
            data = subprocess.check_output(["git", "show", f"{R1_COMMIT}:{R1_PATH}"], cwd=ROOT, stderr=subprocess.DEVNULL)
        except (OSError, subprocess.CalledProcessError) as exc:
            raise LinkError(f"cannot read {R1_PATH} from commit {R1_COMMIT[:7]}; use a full clone or pass --r1-golden") from exc
    return rows_from_bytes(data), sha256_bytes(data)


def projection_digest(rows: list[dict], fields: tuple[str, ...]) -> str:
    """One digest for the listed fields of every row, in order: equal digests mean equal content."""
    payload = [[row["id"], *[row.get(field) for field in fields]] for row in rows]
    return sha256_bytes(json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))


def compare_benchmarks(r1: list[dict], r1_sha: str, r2: list[dict], r2_sha: str, release: dict) -> dict:
    need(r2_sha == release.get("sha256"), "data/golden_v3_r2.jsonl is not the file recorded in review/v3_r2_release.json")
    need(r1_sha == release.get("previous_sha256"), "the V3-R1 file is not the one V3-R2 was derived from")
    need([row["id"] for row in r1] == [row["id"] for row in r2], "the two files do not hold the same ids in the same order")
    fields = sorted({key for row in r1 + r2 for key in row} - {"id"})
    identical_rows = {field: sum(a.get(field) == b.get(field) for a, b in zip(r1, r2, strict=True)) for field in fields}
    only_r1 = sorted(f for f in fields if any(f in a for a in r1) and not any(f in b for b in r2))
    only_r2 = sorted(f for f in fields if any(f in b for b in r2) and not any(f in a for a in r1))
    differing = {f for f, same in identical_rows.items() if same != len(r2)} - set(only_r1) - set(only_r2)
    need(differing <= ONLY_LABELS_MAY_DIFFER, f"fields other than key_facts differ between V3-R1 and V3-R2: {sorted(differing)}")
    need(set(only_r1) <= DROPPED_IN_R2 and not only_r2, f"unexpected field set: only in V3-R1 {only_r1}, only in V3-R2 {only_r2}")
    need(all(len(a["key_facts"]) == len(b["key_facts"]) for a, b in zip(r1, r2, strict=True)),
         "a row has a different number of key-fact labels in V3-R2, so fact numbers cannot be carried over")
    digests = {
        "read_by_systems": {"fields": list(READ_BY_SYSTEMS), "v3_r1": projection_digest(r1, READ_BY_SYSTEMS),
                            "v3_r2": projection_digest(r2, READ_BY_SYSTEMS)},
        "read_by_checks": {"fields": list(READ_BY_CHECKS), "v3_r1": projection_digest(r1, READ_BY_CHECKS),
                           "v3_r2": projection_digest(r2, READ_BY_CHECKS)},
    }
    need(all(d["v3_r1"] == d["v3_r2"] for d in digests.values()), "content read by the systems or the checks differs")
    return {
        "rows": len(r2), "same_ids_in_same_order": True, "rows_identical_by_field": identical_rows,
        "fields_only_in_v3_r1": only_r1, "fields_that_differ": sorted(differing),
        "key_fact_labels": sum(len(b["key_facts"]) for b in r2),
        "rows_with_reworded_labels": sum(a["key_facts"] != b["key_facts"] for a, b in zip(r1, r2, strict=True)),
        "labels_reworded": sum(x != y for a, b in zip(r1, r2, strict=True) for x, y in zip(a["key_facts"], b["key_facts"], strict=True)),
        "label_count_per_row_unchanged": True, "content_digests": digests,
    }


def load_predictions(directory: Path, ids: list[str]) -> tuple[dict[str, list[dict]], dict[str, str]]:
    predictions, digests = {}, {}
    for system in SYSTEMS:
        path = directory / f"predictions_{system}.jsonl"
        need(path.is_file(), f"{path} not found")
        rows = read_jsonl(path)
        need(sorted(row["id"] for row in rows) == sorted(ids), f"{path} does not hold exactly the ids of the golden test")
        predictions[system], digests[system] = rows, sha256_file(path)
    return predictions, digests


def build_key_map(r1: dict[str, dict], r2: dict[str, dict], predictions: dict[str, list[dict]]) -> dict[str, dict]:
    """Every text a rater read, under its V3-R1 key, with the key the same text gets under the V3-R2 labels."""
    mapping: dict[str, dict] = {}
    for system in SYSTEMS:
        for pred in predictions[system]:
            for text in texts_to_judge(pred):
                old = judgment_key(pred["id"], text, r1[pred["id"]].get("key_facts"))
                entry = mapping.setdefault(old, {"v3_r2_key": judgment_key(pred["id"], text, r2[pred["id"]].get("key_facts")),
                                                 "id": pred["id"], "text": text, "systems": []})
                entry["systems"].append(system)
    need(len({entry["v3_r2_key"] for entry in mapping.values()}) == len(mapping), "two rated texts would share one V3-R2 key")
    return mapping


def fact_numbers(cell: str | None) -> set[int]:
    """The fact numbers in a cell, split the way src/evaluate.py splits them."""
    return {int(part) for part in re.split(r"[\s,،;؛]+", cell or "") if part.isdigit() and int(part) > 0}


def cells_differ(row: dict, first: str, second: str) -> bool:
    return (row.get(first) or "").strip().lower() != (row.get(second) or "").strip().lower()


def facts_differ(row: dict) -> bool:
    """Whether the two rater sets marked different facts: "1,3" and "3, 1" are one answer, an empty cell is none."""
    a, b = (row.get("facts_lost_a") or "").strip(), (row.get("facts_lost_b") or "").strip()
    return bool(a) != bool(b) or fact_numbers(a) != fact_numbers(b)


def filled(row: dict, name: str) -> bool:
    return bool((row.get(name) or "").strip())


def cells_overruling_an_agreement(rows: list[dict], dialect_word_keys: set[str]) -> list[str]:
    """Keys of rows where `final` or `facts_lost_final` would replace what the two rater sets agree on.

    The evaluator lets either cell win over the raters' own cells, so one person could change an agreed rating.
    `final` on agreeing verdicts is right in one case only, the one the annotation guidelines name: both said `ok`,
    the word list found a dialect word in that rewrite, and the team writes `dialect_left`."""
    out = []
    for row in rows:
        verdict = (row.get("final") or "").strip().lower()
        if verdict and not cells_differ(row, "rater_a", "rater_b"):
            guideline_case = ((row.get("rater_a") or "").strip().lower() == "ok" and verdict == "dialect_left"
                              and row["key"] in dialect_word_keys)
            if not guideline_case:
                out.append(row["key"])
        if filled(row, "facts_lost_final") and not facts_differ(row) and row["key"] not in out:
            out.append(row["key"])
    return out


def read_sheet(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        header = fh.readline()
        fh.seek(0)
        return list(csv.DictReader(fh, delimiter=";" if header.count(";") > header.count(",") else ","))


def write_sheet(path: Path, columns: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def relink_judgments(rows: list[dict], mapping: dict[str, dict], r1: dict[str, dict], r2: dict[str, dict]) -> list[dict]:
    """The same ratings under V3-R2 keys and labels. Nothing a rater wrote is changed or completed."""
    need({row["key"] for row in rows} == set(mapping), "the rating sheet does not hold exactly the texts of these predictions")
    out = []
    for row in rows:
        entry = mapping[row["key"]]
        need(" ".join((row.get("output") or "").split()) == " ".join(entry["text"].split()),
             f"rating row {row['key']}: its text is not the text of the prediction")
        old, new = r1[entry["id"]]["key_facts"], r2[entry["id"]]["key_facts"]
        reworded = {n for n, (a, b) in enumerate(zip(old, new, strict=True), 1) if a != b}
        marked = fact_numbers(row.get("facts_lost_a")) | fact_numbers(row.get("facts_lost_b"))
        tier = 0 if not reworded else 1 if reworded & marked else 2 if marked else 3
        out.append({
            **{column: row.get(column, "") for column in JUDGMENT_COLUMNS},
            "key": entry["v3_r2_key"],
            "key_facts": "\n".join(f"{n}. {fact}" for n, fact in enumerate(new, 1)),
            "v3_r1_key": row["key"],
            "reworded_facts": ",".join(str(n) for n in sorted(reworded)),
            "recheck": RECHECK.get(tier, ""),
            "reworded_from_to": "\n".join(f"{n}. {old[n - 1]}  →  {new[n - 1]}" for n in sorted(reworded)),
            "recheck_a_done": "", "recheck_b_done": "",
        })
    return out


def blind_recheck_rows(relinked: list[dict], rater: str) -> list[dict]:
    """One rater set's own marks only, for the rows whose labels were reworded, with an empty cell to fill.

    The class of a row is computed from this set's marks alone: a class taken from both sets would tell a
    rater that the other set marked a fact."""
    rows = []
    for row in relinked:
        reworded = fact_numbers(row["reworded_facts"])
        if not reworded:
            continue
        own = fact_numbers(row[f"facts_lost_{rater}"])
        rows.append({"recheck": OWN_RECHECK[1 if reworded & own else 2 if own else 3], "key": row["key"], "source": row["source"],
                     "reference": row["reference"], "key_facts": row["key_facts"], "reworded_from_to": row["reworded_from_to"],
                     "output": row["output"], f"rater_{rater}": row[f"rater_{rater}"],
                     f"facts_lost_{rater}": row[f"facts_lost_{rater}"], f"facts_lost_{rater}_v3_r2": ""})
    return sorted(rows, key=lambda row: (row["recheck"], row["key"]))


def reworded_by_key(mapping: dict[str, dict], r1: dict[str, dict], r2: dict[str, dict]) -> dict[str, set[int]]:
    """For every V3-R2 rating key, the numbers of the labels that were reworded, taken from the two files themselves."""
    return {entry["v3_r2_key"]: {n for n, (a, b) in enumerate(zip(r1[entry["id"]]["key_facts"], r2[entry["id"]]["key_facts"], strict=True), 1)
                                 if a != b} for entry in mapping.values()}


def rating_status(rows: list[dict], sheet_name: str, sheet_sha256: str, reworded: dict[str, set[int]],
                  labels: dict[str, int], word_list_keys: set[str]) -> dict:
    """Where the ratings stand on V3-R2. `complete` is deliberately hard to reach: every rating cell filled, every row
    with a reworded label re-read by both rater sets, no open disagreement, and no word-list conflict left.
    Which rows need the re-check comes from the two golden files, never from a column of the sheet. `word_list_keys`
    are the rewrites the scoring still reports as word list against raters: the annotation guidelines settle one with
    `yes` in `auto_dialect_wrong` or `dialect_left` in `final`, and either takes it off that list."""
    verdict_open = [r for r in rows if cells_differ(r, "rater_a", "rater_b") and not filled(r, "final")]
    facts_open = [r for r in rows if facts_differ(r) and not filled(r, "facts_lost_final")]
    unjudged = [r for r in rows if not (filled(r, "rater_a") and filled(r, "rater_b"))
                or (labels.get(r["key"], 0) and not (filled(r, "facts_lost_a") and filled(r, "facts_lost_b")))]
    to_recheck = [r for r in rows if reworded.get(r["key"])]
    done = {rater: sum((r.get(f"recheck_{rater}_done") or "").strip().lower() == "yes" for r in to_recheck) for rater in ("a", "b")}
    undecided = [r for r in rows if r["key"] in word_list_keys]
    open_rows = {"verdicts": len(verdict_open), "lost_fact_marks": len(facts_open),
                 "rewrites": len({r["key"] for r in verdict_open + facts_open})}
    marks = {r["key"]: fact_numbers(r.get("facts_lost_a")) | fact_numbers(r.get("facts_lost_b")) for r in rows}
    tiers = {RECHECK[1]: 0, RECHECK[2]: 0, RECHECK[3]: 0}
    for r in to_recheck:
        tiers[RECHECK[1 if reworded[r["key"]] & marks[r["key"]] else 2 if marks[r["key"]] else 3]] += 1
    complete = (not open_rows["rewrites"] and not unjudged and not undecided
                and all(count == len(to_recheck) for count in done.values()))
    return {
        "source_sheet": sheet_name, "source_sheet_sha256": sheet_sha256, "rows": len(rows),
        "status": "complete: re-checked under the V3-R2 labels and settled" if complete
                  else "carried over by key and fact number; provisional until re-checked under the V3-R2 labels and settled",
        "complete": complete,
        "recheck_rows": tiers,
        "rechecked_by_rater": {**done, "needed": len(to_recheck)},
        "rows_without_a_reworded_label": len(rows) - len(to_recheck),
        "open_rows": open_rows,
        "rows_with_an_empty_rating_cell": len(unjudged),
        "word_list_decisions_open": len(undecided),
        "final_cells_filled": sum(filled(r, "final") or filled(r, "facts_lost_final") for r in rows),
    }


def golden_commit(path: str) -> str | None:
    try:
        return subprocess.check_output(["git", "log", "-1", "--format=%H %cI", "--", path], cwd=ROOT,
                                       stderr=subprocess.DEVNULL, text=True).strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def score(golden: list[dict], predictions: dict[str, list[dict]], judgments: dict | None, clients: dict, dry_run: bool) -> dict:
    """The evaluator's own scoring, as its command line assembles it."""
    by_id = {system: {row["id"]: row for row in rows} for system, rows in predictions.items()}
    scores = {system: score_system(golden, by_id[system], judgments) for system in SYSTEMS}
    key = "correct" if all(scores[s]["fully_judged"] for s in SYSTEMS) else "auto_pass"
    order = list(SYSTEMS)
    transitions = [{"before": a, "after": b, **count_transitions(scores[a], scores[b], key)} for a, b in zip(order, order[1:], strict=False)]
    meta = {
        "golden": R2_PATH, "n": len(golden), "golden_sha256": sha256_file(ROOT / R2_PATH), "golden_commit": golden_commit(R2_PATH),
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "clients": {system: clients.get(system, "unknown") + " (saved predictions)" for system in SYSTEMS},
        "dry_run": dry_run, "partial": False, "agreement": rater_agreement(judgments) if judgments else None,
        "needs": score_needs(golden),
    }
    if meta["needs"]:
        meta["guessing"] = score_guessing(golden, scores)
        meta["deployed"] = score_deployed(meta["needs"], scores["full"])
    meta["checker"] = score_checker(scores["full"])
    return {"meta": meta, "scores": scores, "transitions": transitions}


LABEL_FREE_SCORES = ("n", "released", "withheld", "no_output", "repaired", "auto_pass", "correct", "fully_judged", "judged",
                     "verdicts_judged", "facts_judged", "released_with_fact_error", "released_with_added_fact", "list_vs_raters",
                     "error_counts", "chrf_mean")
LABEL_FREE_ROWS = ("id", "status", "repaired", "released", "errors", "fact_error", "auto_pass", "judged", "verdict_judged",
                   "facts_judged", "correct", "chrf", "output", "detail", "list_vs_raters", "detail_problem", "candidate",
                   "candidate_problem")


# What the checks decide on their own. No rating cell can change these, except that `auto_pass` moves on a row where
# the raters overrule the word list; the scoring compared here applies no rating, so it has no such row.
AUTOMATIC_SCORES = ("n", "released", "withheld", "no_output", "repaired", "auto_pass", "released_with_fact_error",
                    "released_with_added_fact", "chrf_mean")
AUTOMATIC_ROWS = ("id", "status", "repaired", "released", "fact_error", "auto_pass", "chrf", "output", "detail", "candidate")


def automatic_errors(row: dict) -> list[str]:
    """The errors of a row that the checks found on their own; a rated row also lists what the raters found."""
    return [e for e in row["errors"] if e in AUTO_ERRORS and (e != "dialect_left" or row["detail"].get("dialect_words"))]


def compare_automatic(r1_metrics: dict, unrated: dict) -> dict:
    """The V3-R2 scoring with no rating applied, against the V3-R1 scoring: what the checks decide on their own must be
    equal count by count and row by row. This holds whatever the raters later write, so it is checked on every path."""
    same = {}
    for system in SYSTEMS:
        a, b = r1_metrics["scores"][system], unrated["scores"][system]
        rows_a, rows_b = a["per_example"], b["per_example"]
        same[system] = (
            all(a[k] == b[k] for k in AUTOMATIC_SCORES)
            and [{k: row[k] for k in AUTOMATIC_ROWS} for row in rows_a] == [{k: row[k] for k in AUTOMATIC_ROWS} for row in rows_b]
            and [automatic_errors(row) for row in rows_a] == [row["errors"] for row in rows_b])
    return {
        "scores_and_rows_identical": same,
        "missing_detail_check_identical": r1_metrics["meta"].get("needs") == unrated["meta"].get("needs"),
        "guessing_table_identical": automatic_guessing(r1_metrics["meta"].get("guessing")) == automatic_guessing(unrated["meta"].get("guessing")),
    }


def automatic_guessing(table: dict | None) -> dict:
    """The guessing table without `content_added`, its one count that comes from the raters."""
    return {system: {k: v for k, v in row.items() if k != "content_added"} for system, row in (table or {}).items()}


def all_identical(checks: dict) -> bool:
    return all(all(value.values()) if isinstance(value, dict) else value for name, value in checks.items() if name.endswith("_identical"))


def compare_with_r1(r1_metrics: dict, r2_metrics: dict) -> dict:
    """With the same marks carried over: what must not move when only labels are reworded, and the label statistics that may."""
    same, moved = {}, {}
    for system in SYSTEMS:
        a, b = r1_metrics["scores"][system], r2_metrics["scores"][system]
        rows_a, rows_b = a["per_example"], b["per_example"]
        same[system] = (
            all(a[k] == b[k] for k in LABEL_FREE_SCORES)
            and [{k: row[k] for k in LABEL_FREE_ROWS} for row in rows_a] == [{k: row[k] for k in LABEL_FREE_ROWS} for row in rows_b]
            and [[(f["n"], f["lost"], f["disputed"]) for f in row["facts"]] for row in rows_a]
            == [[(f["n"], f["lost"], f["disputed"]) for f in row["facts"]] for row in rows_b])
        moved[system] = {k: {"v3_r1": a["key_facts"][k], "v3_r2": b["key_facts"][k]}
                         for k in a["key_facts"] if a["key_facts"][k] != b["key_facts"][k]}
    return {
        "scores_and_rows_identical": same,
        "transitions_identical": r1_metrics["transitions"] == r2_metrics["transitions"],
        "checker_table_identical": r1_metrics["meta"].get("checker") == r2_metrics["meta"].get("checker"),
        "missing_detail_check_identical": r1_metrics["meta"].get("needs") == r2_metrics["meta"].get("needs"),
        "deployed_identical": r1_metrics["meta"].get("deployed") == r2_metrics["meta"].get("deployed"),
        "label_statistics_that_changed": moved,
    }


def sign_test(better: int, worse: int) -> float:
    n = better + worse
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(better, worse) + 1)) / 2**n) if n else 1.0


def public_score(result: dict) -> dict:
    """The aggregate of one system without any text, in the shape of results/public_v3_r1_summary.json."""
    out = {k: result[k] for k in ("n", "released", "withheld", "no_output", "repaired", "auto_pass", "correct", "fully_judged",
                                  "judged", "released_with_fact_error", "released_with_added_fact", "key_facts", "error_counts",
                                  "chrf_mean")}
    out["key_facts"], out["error_counts"] = dict(out["key_facts"]), dict(out["error_counts"])
    if not out["key_facts"]["judged"]:
        for key in ("lost", "lost_checker_reads", "lost_outside_checker", "lost_although_found_automatically", "disputed"):
            out["key_facts"][key] = None
    if not result["verdicts_judged"]:
        for key in HUMAN_ERRORS:
            out["error_counts"][key] = None
    return out


def public_summary(metrics: dict, digests: dict[str, str], linkage: dict, carried_over: bool) -> dict:
    meta, scores = metrics["meta"], metrics["scores"]
    needs, full = meta["needs"], scores["full"]
    exact, needless = needs["asked_exactly"] / needs["incomplete"], needs["needless_asks"] / needs["complete"]
    targets = {
        "T1": {"status": "pending_human_judgments"},
        "T2": {"status": "pending_human_judgments"},
        "T3": {"withheld": full["withheld"], "denominator": full["n"], "withholding_limit_met": full["withheld"] <= 15,
               "status": "not_met" if full["withheld"] > 15 else "pending_human_judgments"},
        "T4": {"exact_requests": needs["asked_exactly"], "incomplete": needs["incomplete"],
               "needless_requests": needs["needless_asks"], "complete": needs["complete"],
               "status": "met" if exact >= .8 and needless <= .1 else "not_met"},
    }
    summary = {
        "release": "Golden V3-R2", "golden_sha256": meta["golden_sha256"], "linkage_record": "review/v3_r2_linkage.json",
        "clients": meta["clients"], "prediction_sha256": digests,
        "systems": {name: public_score(scores[name]) for name in SYSTEMS}, "targets": targets,
        "needs": {k: v for k, v in needs.items() if k not in ("rows", "missed_ids", "inexact_ids", "needless_ids")},
        "interpretation": "Automatic passes do not establish semantic correctness. Unjudged human outcomes are null or pending, never zero.",
    }
    complete = bool(carried_over and linkage["ratings"]["complete"])
    status = "complete" if complete else "carried_over_provisional" if carried_over else "pending"
    for name in SYSTEMS:
        summary["systems"][name]["human_judgment_status"] = status
    if carried_over:
        transition = next(t for t in metrics["transitions"] if t["before"] == "baseline" and t["after"] == "tuned")
        better, worse = transition["wrong_to_right"], transition["right_to_wrong"]
        if complete and all(scores[name]["fully_judged"] for name in SYSTEMS):
            # The recorded targets, applied as the V3-R1 summary script applies them.
            checker = meta["checker"]
            p_value = sign_test(better, worse)
            targets["T1"] = {"net_gain": better - worse, "wrong_to_right": better, "right_to_wrong": worse, "two_sided_sign_test_p": p_value,
                             "status": "met" if better - worse >= 10 and p_value < .05 else "not_met"}
            if not checker["released_not_judged"]:
                targets["T2"] = {"released_problems": checker["released_problem"], "released": full["released"],
                                 "status": "met" if checker["released_problem"] <= 3 else "not_met"}
            if not checker["withheld_not_judged"]:
                targets["T3"].update(incorrect_withholds=checker["withheld_fine"],
                                     status="met" if full["withheld"] <= 15 and checker["withheld_fine"] <= 5 else "not_met")
        summary["human_ratings"] = {
            "status": status,
            "basis": "Ratings given under the V3-R1 labels, then re-checked by both rater sets under the V3-R2 labels and settled." if complete
                     else "Ratings given under the V3-R1 labels, carried to V3-R2 by key and fact number. They become V3-R2 ratings "
                          "only when the raters have re-checked the rows whose labels were reworded and settled the open rows.",
            "recheck_rows": linkage["ratings"]["recheck_rows"], "rechecked_by_rater": linkage["ratings"]["rechecked_by_rater"],
            "open_rows": linkage["ratings"]["open_rows"],
            "agreement": meta.get("agreement"),
            "transitions": [{k: v for k, v in t.items() if not k.endswith("_ids")} for t in metrics["transitions"]],
            "untuned_to_tuned": {"measured_on": transition["key"], "wrong_to_right": better, "right_to_wrong": worse,
                                 "net": better - worse, "two_sided_sign_test_p": sign_test(better, worse)},
            "checker": meta["checker"],
        }
    return summary


def compare_runs(first: dict[str, list[dict]], second: dict[str, list[dict]]) -> dict:
    """Two sets of prediction files, message by message: the check to make after running the systems again."""
    report = {}
    for system in SYSTEMS:
        a, b = ({row["id"]: row for row in rows} for rows in (first[system], second[system]))
        report[system] = {
            "messages": len(a),
            "identical_output": sum(a[i].get("output") == b[i].get("output") for i in a),
            "identical_judged_text": sum(texts_to_judge(a[i]) == texts_to_judge(b[i]) for i in a),
            "same_release_decision": sum(a[i].get("released") == b[i].get("released") for i in a),
            "same_status": sum(a[i].get("status") == b[i].get("status") for i in a),
            "identical_record": sum(a[i] == b[i] for i in a),
        }
    return report


def runs_agree(report: dict) -> bool:
    """Two runs agree when every message has the same judged text, release decision and status. `identical_record`
    is reported but not required: a later version of the code may write other fields into a prediction row."""
    return all(counts[name] == counts["messages"] for counts in report.values()
               for name in ("identical_judged_text", "same_release_decision", "same_status"))


def run(args: argparse.Namespace) -> int:
    r1, r1_sha = load_r1(args.r1_golden)
    r2, r2_sha = read_jsonl(ROOT / R2_PATH), sha256_file(ROOT / R2_PATH)
    release = json.loads((ROOT / RELEASE_RECORD).read_text(encoding="utf-8"))
    benchmarks = compare_benchmarks(r1, r1_sha, r2, r2_sha, release)
    print(f"V3-R2 {r2_sha[:12]} against V3-R1 {r1_sha[:12]}: {benchmarks['rows']} rows, everything the systems and the checks read is "
          f"identical; {benchmarks['labels_reworded']} of {benchmarks['key_fact_labels']} key-fact labels reworded in "
          f"{benchmarks['rows_with_reworded_labels']} rows")
    linkage = {
        "recorded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "benchmark": {"file": R2_PATH, "sha256": r2_sha, "commit": golden_commit(R2_PATH)},
        "previous": {"file": R1_PATH, "sha256": r1_sha, "read_from_commit": None if args.r1_golden else R1_COMMIT},
        "what_the_code_reads": {
            "the models and the pipeline": list(READ_BY_SYSTEMS),
            "automatic checks, missing-detail rule, training-overlap filter": list(READ_BY_CHECKS),
            "rating keys and key-fact statistics only": ["key_facts"],
        },
        "comparison": benchmarks,
    }
    if not args.predictions:
        print("no --predictions given: the benchmark checks passed, nothing was scored or written")
        return 0

    source = Path(args.predictions)
    ids = [row["id"] for row in r2]
    predictions, digests = load_predictions(source, ids)
    recorded = json.loads((ROOT / R1_PUBLIC_SUMMARY).read_text(encoding="utf-8"))["prediction_sha256"]
    need(recorded == digests, f"the prediction files are not the ones recorded in {R1_PUBLIC_SUMMARY}")
    if args.compare:
        other, other_digests = load_predictions(Path(args.compare), ids)
        report = compare_runs(predictions, other)
        print(json.dumps({"first": digests, "second": other_digests, "comparison": report,
                          "same_texts_decisions_and_statuses": runs_agree(report)}, ensure_ascii=False, indent=2))
        return 0 if runs_agree(report) else 1

    run_meta = json.loads((source / "run_meta.json").read_text(encoding="utf-8"))
    need(run_meta.get("golden_sha256") == r1_sha, "these predictions were not made with the V3-R1 file")
    r1_by_id, r2_by_id = ({row["id"]: row for row in rows} for rows in (r1, r2))
    mapping = build_key_map(r1_by_id, r2_by_id, predictions)
    linkage["predictions"] = {
        "made_with_golden_sha256": r1_sha, "run_created_utc": run_meta.get("created_utc"), "clients": run_meta.get("clients"),
        "sha256": digests, "equal_to_digests_recorded_by_the_run": True, "edited": False,
        "why_they_hold_for_v3_r2": "The systems read only the fields listed above, and those are identical in both files.",
    }
    linkage["rating_keys"] = {"rated_texts": len(mapping), "distinct_v3_r2_keys": len({e["v3_r2_key"] for e in mapping.values()}),
                              "keys_unchanged": sum(old == e["v3_r2_key"] for old, e in mapping.items())}
    if not args.out:
        print(f"predictions verified ({len(mapping)} rated texts map one to one); no --out given, nothing was written")
        return 0

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for system in SYSTEMS:
        if (out / f"predictions_{system}.jsonl").resolve() != (source / f"predictions_{system}.jsonl").resolve():
            shutil.copyfile(source / f"predictions_{system}.jsonl", out / f"predictions_{system}.jsonl")
        need(sha256_file(out / f"predictions_{system}.jsonl") == digests[system], f"copy of predictions_{system}.jsonl differs")
    with open(out / "key_map_v3_r1_to_v3_r2.jsonl", "w", encoding="utf-8") as fh:
        for old, entry in sorted(mapping.items()):
            fh.write(json.dumps({"v3_r1_key": old, "v3_r2_key": entry["v3_r2_key"], "id": entry["id"], "systems": entry["systems"]},
                                ensure_ascii=False) + "\n")

    judgments, rated, rated_sheet = None, None, None
    fact_counts = {entry["v3_r2_key"]: len(r2_by_id[entry["id"]]["key_facts"]) for entry in mapping.values()}
    if args.judgments:
        sheet = read_sheet(Path(args.judgments))
        need(len(sheet) == len({row["key"] for row in sheet}), "the rating sheet holds a key twice")
        rated, rated_sheet = relink_judgments(sheet, mapping, r1_by_id, r2_by_id), Path(args.judgments)
        write_sheet(out / "judgments_carried_over.csv", JUDGMENT_COLUMNS + EXTRA_COLUMNS, rated)
        for rater in ("a", "b"):
            rows = blind_recheck_rows(rated, rater)
            write_sheet(out / f"recheck_rater_{rater.upper()}.csv", list(rows[0].keys()) if rows else ["key"], rows)
        judgments = load_judgments(out / "judgments_carried_over.csv", fact_counts)
    elif args.r2_judgments:
        # A sheet already on V3-R2 keys: the carried-over sheet after the raters' re-check and adjudication.
        rated, rated_sheet = read_sheet(Path(args.r2_judgments)), Path(args.r2_judgments)
        need(len(rated) == len({row["key"] for row in rated}), "the V3-R2 rating sheet holds a key twice")
        need({row["key"] for row in rated} == set(fact_counts), "the V3-R2 rating sheet does not hold exactly the texts of these predictions")
        judgments = load_judgments(args.r2_judgments, fact_counts)

    metrics = score(r2, predictions, judgments, run_meta.get("clients", {}), bool(run_meta.get("dry_run")))
    metrics["meta"]["relinked_from"] = {"golden_sha256": r1_sha, "record": "review/v3_r2_linkage.json"}
    if rated is not None:
        scored_rows = [row for system in SYSTEMS for row in metrics["scores"][system]["per_example"] if row.get("key")]
        overruling = cells_overruling_an_agreement(rated, {row["key"] for row in scored_rows if row["detail"].get("dialect_words")})
        need(not overruling, f"`final` or `facts_lost_final` is filled where the two rater sets agree, in {len(overruling)} row(s): "
                             f"{', '.join(overruling[:5])}. These cells settle a disagreement; they do not replace an agreement")
        word_list = {row["key"] for row in scored_rows if row.get("list_vs_raters")}
        linkage["ratings"] = rating_status(rated, rated_sheet.name, sha256_file(rated_sheet), reworded_by_key(mapping, r1_by_id, r2_by_id),
                                           fact_counts, word_list)
    if args.r1_metrics:
        r1_metrics = json.loads(Path(args.r1_metrics).read_text(encoding="utf-8"))
        unrated = metrics if judgments is None else score(r2, predictions, None, run_meta.get("clients", {}), bool(run_meta.get("dry_run")))
        checks = {"automatic_scoring_without_ratings": compare_automatic(r1_metrics, unrated)}
        need(all_identical(checks["automatic_scoring_without_ratings"]), "an automatic score differs from the V3-R1 result")
        if args.judgments:
            # The same marks under new keys: every figure that does not depend on label wording has to be equal as well.
            checks.update(compare_with_r1(r1_metrics, metrics))
            need(all_identical(checks), "a score that does not depend on label wording differs from the V3-R1 result")
        elif args.r2_judgments:
            # Re-checked and settled marks may differ from the V3-R1 marks, so the rated figures are not compared.
            checks["rated_figures"] = "not compared: these ratings were re-checked under the V3-R2 labels"
            checks["rows_where_the_raters_overruled_the_word_list"] = {
                system: [row["id"] for row, auto in zip(metrics["scores"][system]["per_example"], unrated["scores"][system]["per_example"], strict=True)
                         if row["auto_pass"] != auto["auto_pass"]] for system in SYSTEMS}
        linkage["against_v3_r1_scores"] = checks
    (out / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    human = ("No human rating is included." if not judgments
             else "Human ratings were re-checked under the V3-R2 labels and settled." if linkage["ratings"]["complete"]
             else "Human ratings are carried over and provisional.")
    note = f"> V3-R2 labels, V3-R1 prediction files (see review/v3_r2_linkage.json). {human}\n\n"
    (out / "report.md").write_text(note + render_markdown(metrics["meta"], metrics["scores"], metrics["transitions"], r2), encoding="utf-8")

    public_root = Path(args.public_root) if args.public_root else ROOT
    (public_root / "review").mkdir(parents=True, exist_ok=True)
    (public_root / "results").mkdir(parents=True, exist_ok=True)
    (public_root / "review/v3_r2_linkage.json").write_text(json.dumps(linkage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (public_root / "results/public_v3_r2_summary.json").write_text(
        json.dumps(public_summary(metrics, digests, linkage, judgments is not None), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for system in SYSTEMS:
        r = metrics["scores"][system]
        label = "not judged" if not judgments else f"{r['correct']}" + ("" if linkage["ratings"]["complete"] else " (carried over, provisional)")
        print(f"  {system:8s} released {r['released']}/{r['n']}  auto-pass {r['auto_pass']}  correct {label}")
    print(f"wrote {out}/ (per-example files), review/v3_r2_linkage.json and results/public_v3_r2_summary.json")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--r1-golden", help="the V3-R1 file; default: read it from the commit that still holds it")
    parser.add_argument("--predictions", help="directory with the predictions_<system>.jsonl files and run_meta.json of the V3-R1 run")
    parser.add_argument("--judgments", help="merged rating sheet on V3-R1 keys; it is carried over, never edited")
    parser.add_argument("--r2-judgments", help="rating sheet already on V3-R2 keys, after the raters' re-check and adjudication")
    parser.add_argument("--r1-metrics", help="metrics.json of the V3-R1 scoring as the run delivered it (no word-list overrule in it), to confirm "
                                             "that the automatic scores do not move and, with carried-over ratings, that no label-free figure moves")
    parser.add_argument("--out", help="where the per-example V3-R2 files go")
    parser.add_argument("--public-root", help="where the review/ and results/ aggregates are written; default: this repository")
    parser.add_argument("--compare", help="a second directory of prediction files, to compare message by message")
    args = parser.parse_args(argv)
    try:
        return run(args)
    except LinkError as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
