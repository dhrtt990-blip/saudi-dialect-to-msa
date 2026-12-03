import copy
import pytest
from scripts.local_latency_audit import aggregates, stats, verify_records, PLAN

def fixture():
    rows = [
        dict(order=i, phase=phase, scenario=scenario, case=case, status=status,
             expected_status=status, status_matches=True,
             attempts=0 if scenario == "missing" else 1,
             released=status.startswith("OK"), elapsed_ms=float(i))
        for i, (phase, scenario, case, status) in enumerate(PLAN, 1)
    ]
    evidence = dict(requests=rows, **aggregates(rows), cold_ms=1.0, warm_same_case_ms=2.0)
    return [{k: str(v) for k, v in r.items()} for r in rows], evidence

def test_aggregates_and_records():
    rows, evidence = fixture()
    a = verify_records(rows, evidence)
    assert a["aggregate_all"]["mean_ms"] == 6.5
    assert a["aggregate_warm_inference"]["n"] == 9
    assert a["aggregate_missing_details"]["n"] == 2

def test_reject_mismatched_csv():
    rows, evidence = fixture()
    rows[1]["elapsed_ms"] = "999"
    with pytest.raises(ValueError, match="CSV/JSON mismatch"):
        verify_records(rows, evidence)

def test_reject_mismatched_summary():
    rows, evidence = fixture()
    evidence = copy.deepcopy(evidence)
    evidence["aggregate_all"]["mean_ms"] = 123
    with pytest.raises(ValueError, match="does not reconcile"):
        verify_records(rows, evidence)

def test_invalid_elapsed():
    with pytest.raises(ValueError, match="invalid elapsed"):
        stats([{"elapsed_ms": -1}])
