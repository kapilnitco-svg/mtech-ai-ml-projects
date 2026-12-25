import pytest
from src.agent import detect_anomalies, investigate, validate_input

def sample():
    return {"period":"2026-12","budget":1000,"spend":[
        {"service":"compute","current":700,"baseline":400},
        {"service":"storage","current":200,"baseline":190}]}

def test_detects_large_increase_and_severity():
    result = detect_anomalies(sample()["spend"])
    assert len(result) == 1
    assert result[0]["service"] == "compute"
    assert result[0]["severity"] == "high"

def test_investigation_retrieves_service_playbook_and_holds():
    result = investigate(sample())
    assert result["decision"] == "REVIEW_REQUIRED"
    assert result["human_approval_required"] is True
    assert "Inspect idle instances and autoscaling history" in result["investigation_plans"][0]["recommended_checks"]
    assert result["actions_executed"] == []

def test_no_anomaly_when_increase_below_threshold():
    assert detect_anomalies([{"service":"storage","current":210,"baseline":200}]) == []

def test_rejects_invalid_budget():
    with pytest.raises(ValueError):
        validate_input({"period":"x","budget":0,"spend":[{"service":"x","current":1,"baseline":1}]})

def test_budget_overrun_requires_review():
    data={"period":"x","budget":100,"spend":[{"service":"compute","current":120,"baseline":110}]}
    assert investigate(data)["human_approval_required"] is True
