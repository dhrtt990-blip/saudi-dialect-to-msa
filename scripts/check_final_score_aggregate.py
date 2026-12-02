"""Check the public aggregate's internal consistency, not its private rating provenance."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def check(final: dict, previous: dict, targets: dict, golden_digest: str) -> dict:
    require(final["golden_sha256"] == previous["golden_sha256"] == golden_digest,
            "golden digest mismatch")
    require(final["prediction_sha256"] == previous["prediction_sha256"],
            "recorded prediction digests differ")
    systems = final["systems"]
    for name in ("baseline", "tuned", "full"):
        s = systems[name]
        require(s["auto_pass"] == previous["systems"][name]["auto_pass"],
                f"{name}: automatic count differs from prior record")
        require(s["released"] + s["withheld"] + s["no_output"] == s["n"] == 100,
                f"{name}: input totals do not reconcile")
        require(0 <= s["correct"] <= s["released"], f"{name}: invalid correct count")
        k = s["key_facts"]
        require(k["lost"] == k["lost_checker_reads"] + k["lost_outside_checker"],
                f"{name}: lost fact counts do not reconcile")
        require(k["disputed"] == 0 and k["judged"] == k["labelled"],
                f"{name}: incomplete published fact counts")
        require(s["fully_judged"] and s["human_judgment_status"] == "complete",
                f"{name}: incomplete published status")
    h = final["human_ratings"]
    require(h["rechecked_by_rater"] == {"a": 198, "b": 198, "needed": 198},
            "published rechecks incomplete")
    require(h["open_rows"] == {"verdicts": 0, "lost_fact_marks": 0, "rewrites": 0},
            "published unresolved rows")
    a = h["agreement"]
    require(a["judged_by_both"] == a["facts_judged_by_both"] == 206,
            "rating denominators differ")
    require(math.isclose(a["rate"], a["agree"] / a["judged_by_both"]),
            "agreement rate mismatch")
    require(0 <= a["facts_agree"] <= a["facts_judged_by_both"],
            "invalid fact agreement")
    t = final["targets"]
    gain = systems["tuned"]["correct"] - systems["baseline"]["correct"]
    better, worse = t["T1"]["wrong_to_right"], t["T1"]["right_to_wrong"]
    require(gain == better - worse == t["T1"]["net_gain"], "T1 gain mismatch")
    n = better + worse
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(min(better, worse) + 1)) / 2**n)
    require(math.isclose(p, t["T1"]["two_sided_sign_test_p"]), "T1 p mismatch")
    transition = next(z for z in h["transitions"] if z["before"] == "baseline" and z["after"] == "tuned")
    require(transition["wrong_to_right"] == better and transition["right_to_wrong"] == worse
            and transition["stayed_right"] + worse == systems["baseline"]["correct"]
            and transition["stayed_right"] + better == systems["tuned"]["correct"]
            and sum(transition[k] for k in ("wrong_to_right", "right_to_wrong", "stayed_right", "stayed_wrong")) == 100,
            "transition counts do not reconcile")
    c = h["checker"]
    require(c["released_fine"] + c["released_problem"] + c["released_not_judged"] == systems["full"]["released"],
            "released checker count mismatch")
    require(c["withheld_fine"] + c["withheld_problem"] + c["withheld_not_judged"] == systems["full"]["withheld"],
            "withheld checker count mismatch")
    require(c["released_not_judged"] == c["withheld_not_judged"] == 0, "checker not fully judged")
    require(t["T2"]["released_problems"] == c["released_problem"] and
            t["T2"]["released"] == systems["full"]["released"], "T2 mismatch")
    require(t["T3"]["withheld"] == systems["full"]["withheld"] and
            t["T3"]["incorrect_withholds"] == c["withheld_fine"], "T3 mismatch")
    needs = final["needs"]
    require(t["T4"]["exact_requests"] == needs["asked_exactly"] and
            t["T4"]["needless_requests"] == needs["needless_asks"] and
            t["T4"]["incomplete"] == needs["incomplete"] and
            t["T4"]["complete"] == needs["complete"], "T4 mismatch")
    met = {
        "T1": gain >= targets["T1"]["net_improvement_min"] and p < targets["T1"]["exact_two_sided_sign_test_p_max_exclusive"],
        "T2": c["released_problem"] <= targets["T2"]["full_released_human_errors_max"],
        "T3": t["T3"]["withheld"] <= targets["T3"]["withheld_max"] and c["withheld_fine"] <= targets["T3"]["incorrect_withholds_max"],
        "T4": needs["asked_exactly"] / needs["incomplete"] >= targets["T4"]["exact_missing_detail_recall_min"] and
              needs["needless_asks"] / needs["complete"] <= targets["T4"]["needless_ask_rate_max"],
    }
    for name, ok in met.items():
        require(t[name]["status"] == ("met" if ok else "not_met"), f"{name}: status mismatch")
    return {"scope": "public aggregate consistency only; private judgments not reproduced",
            "correct": {k: v["correct"] for k, v in systems.items()},
            "net_gain": gain, "sign_test_p": p, "targets_met": met,
            "checker_precision": c["withheld_problem"] / (c["withheld_problem"] + c["withheld_fine"]),
            "checker_recall": c["withheld_problem"] / (c["withheld_problem"] + c["released_problem"])}


def read_json(relative: str) -> dict:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def main() -> None:
    digest = hashlib.sha256((ROOT / "data/golden_v3_r2.jsonl").read_bytes()).hexdigest()
    report = check(read_json("results/v3_r2_final_scores.json"),
                   read_json("results/public_v3_r2_summary.json"),
                   read_json("review/v3_r1_targets.json"), digest)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
