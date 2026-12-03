import hashlib

import pytest

from scripts.check_final_score_aggregate import ROOT, check, read_json


def inputs():
    return (read_json("results/v3_r2_final_scores.json"),
            read_json("results/public_v3_r2_summary.json"),
            read_json("review/v3_r1_targets.json"),
            hashlib.sha256((ROOT / "data/golden_v3_r2.jsonl").read_bytes()).hexdigest())


def test_published_final_score_consistency():
    result = check(*inputs())
    assert result["correct"] == {"baseline": 33, "tuned": 44, "full": 44}
    assert result["targets_met"] == {"T1": False, "T2": False, "T3": True, "T4": True}
    assert result["sign_test_p"] == pytest.approx(0.07075554598122835)


def test_reject_inconsistent_gain():
    final, previous, targets, digest = inputs()
    final["targets"]["T1"]["net_gain"] += 1
    with pytest.raises(ValueError, match="T1 gain mismatch"):
        check(final, previous, targets, digest)


def test_reject_wrong_target_status():
    final, previous, targets, digest = inputs()
    final["targets"]["T1"]["status"] = "met"
    with pytest.raises(ValueError, match="T1: status mismatch"):
        check(final, previous, targets, digest)
