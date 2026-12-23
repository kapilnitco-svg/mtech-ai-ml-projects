import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from agent import classify_incident, plan_response, read_service_metrics, search_runbook

def test_critical_incident_classification():
    assert classify_incident({"title": "Possible security breach"}) == "critical"

def test_runbook_retrieval_matches_latency():
    result = search_runbook("high api latency")
    assert result["topic"] == "high api latency"
    assert "p95 latency" in result["checks"][0].lower()

def test_metrics_are_normalized():
    assert read_service_metrics({"availability": "98.5"})["availability"] == 98.5

def test_high_severity_requires_human_approval_and_never_executes():
    result = plan_response({"id": "INC-7", "title": "Production service unavailable"}, {"availability": 97, "error_rate": 8})
    assert result["severity"] == "high"
    assert result["approval_required"] is True
    assert result["execution_status"] == "recommendation_only"
    assert result["proposed_action"] == "request_on_call_review"

def test_unknown_incident_uses_safe_fallback():
    result = plan_response({"title": "Something unusual"}, {})
    assert result["runbook"] == "general investigation"
    assert result["recommended_checks"]
