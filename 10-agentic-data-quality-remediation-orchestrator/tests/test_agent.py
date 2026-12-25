import pytest
from src.agent import detect_issues, orchestrate, profile_batch, validate_batch

def sample():
    return {"batch_id":"b1","required_columns":["id","amount","status"],"allowed_statuses":["OK","NEW"],
      "rows":[{"id":"1","amount":10,"status":"OK"},{"id":"1","amount":10,"status":"OK"},
              {"id":None,"amount":-2,"status":"BAD"}]}

def test_profile_counts_nulls_and_duplicates():
    p=profile_batch(sample())
    assert p["null_counts"]["id"] == 1
    assert p["duplicate_row_indices"] == [1]

def test_detects_multiple_quality_issues():
    b=sample()
    issues=detect_issues(b,profile_batch(b))
    assert {x["type"] for x in issues} >= {"null_values","duplicate_rows","enum_drift","negative_amount"}

def test_orchestrator_quarantines_without_mutating_source():
    b=sample()
    result=orchestrate(b)
    assert result["status"] == "QUARANTINE_RECOMMENDED"
    assert result["source_mutated"] is False
    assert all(p["requires_human_approval"] for p in result["remediation_proposals"])
    assert len(b["rows"]) == 3

def test_clean_batch_passes():
    b={"batch_id":"clean","required_columns":["id"],"rows":[{"id":"x"}]}
    assert orchestrate(b)["status"] == "PASS"

def test_invalid_batch_rejected():
    with pytest.raises(ValueError):
        validate_batch({"batch_id":"x","required_columns":[],"rows":[1]})
