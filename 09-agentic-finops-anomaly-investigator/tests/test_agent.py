import pytest

from src.agent import detect_anomalies, investigate, validate_input


def sample():
    return {
        "period": "2026-12",
        "budget": 1000,
        "spend": [
            {"service": "compute", "current": 700, "baseline": 400},
            {"service": "storage", "current": 200, "baseline": 190},
        ],
    }


def test_detects_large_increase_and_severity():
    result = detect_anomalies(sample()["spend"])
    assert len(result) == 1
    assert result[0]["service"] == "compute"
    assert result[0]["severity"] == "high"
    assert result[0]["increase_pct"] == 75.0


def test_investigation_retrieves_service_playbook_and_holds():
    result = investigate(sample())
    assert result["decision"] == "REVIEW_REQUIRED"
    assert result["human_approval_required"] is True
    assert "Inspect idle instances and autoscaling history" in result["investigation_plans"][0]["recommended_checks"]
    assert result["actions_executed"] == []


def test_no_anomaly_when_increase_below_threshold():
    assert detect_anomalies([{"service": "storage", "current": 210, "baseline": 200}]) == []


def test_zero_baseline_is_flagged_without_fake_percentage():
    result = detect_anomalies([{"service": "new-service", "current": 500, "baseline": 0}])
    assert len(result) == 1
    assert result[0]["increase_pct"] is None
    assert result[0]["baseline_zero"] is True
    assert result[0]["severity"] == "high"


@pytest.mark.parametrize("bad_budget", [0, -1, float("nan"), float("inf"), True])
def test_rejects_invalid_budget(bad_budget):
    data = sample()
    data["budget"] = bad_budget
    with pytest.raises(ValueError):
        validate_input(data)


@pytest.mark.parametrize("bad_value", [-1, float("nan"), float("inf"), True, "100"])
def test_rejects_invalid_spend_values(bad_value):
    data = sample()
    data["spend"][0]["current"] = bad_value
    with pytest.raises(ValueError):
        validate_input(data)


def test_rejects_duplicate_services_and_invalid_rows():
    data = sample()
    data["spend"].append(dict(data["spend"][0]))
    with pytest.raises(ValueError, match="Duplicate service"):
        validate_input(data)
    data["spend"][0] = None
    with pytest.raises(ValueError, match="must be an object"):
        validate_input(data)


def test_rejects_invalid_anomaly_threshold():
    with pytest.raises(ValueError):
        detect_anomalies(sample()["spend"], threshold=float("nan"))


def test_budget_overrun_requires_review():
    data = {"period": "x", "budget": 100, "spend": [{"service": "compute", "current": 120, "baseline": 110}]}
    assert investigate(data)["human_approval_required"] is True
