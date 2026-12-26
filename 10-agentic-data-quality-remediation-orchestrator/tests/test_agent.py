import pytest

from src.agent import detect_issues, orchestrate, profile_batch, validate_batch


def sample():
    return {
        "batch_id": "b1",
        "required_columns": ["id", "amount", "status"],
        "allowed_statuses": ["OK", "NEW"],
        "rows": [
            {"id": "1", "amount": 10, "status": "OK"},
            {"id": "1", "amount": 10, "status": "OK"},
            {"id": None, "amount": -2, "status": "BAD"},
        ],
    }


def test_profile_counts_nulls_and_duplicates():
    profile = profile_batch(sample())
    assert profile["null_counts"]["id"] == 1
    assert profile["duplicate_row_indices"] == [1]


def test_detects_multiple_quality_issues():
    batch = sample()
    issues = detect_issues(batch, profile_batch(batch))
    assert {item["type"] for item in issues} >= {"null_values", "duplicate_rows", "enum_drift", "negative_amount"}


def test_orchestrator_quarantines_without_mutating_source():
    batch = sample()
    before = [row.copy() for row in batch["rows"]]
    result = orchestrate(batch)
    assert result["status"] == "QUARANTINE_RECOMMENDED"
    assert result["source_mutated"] is False
    assert all(item["requires_human_approval"] for item in result["remediation_proposals"])
    assert batch["rows"] == before


def test_clean_batch_passes():
    batch = {"batch_id": "clean", "required_columns": ["id"], "rows": [{"id": "x"}]}
    assert orchestrate(batch)["status"] == "PASS"


def test_invalid_batch_rejected():
    with pytest.raises(ValueError):
        validate_batch({"batch_id": "x", "required_columns": [], "rows": [1]})


@pytest.mark.parametrize("bad", [
    None, {}, {"batch_id": "", "required_columns": [], "rows": []},
    {"batch_id": "x", "required_columns": ["id", "id"], "rows": []},
    {"batch_id": "x", "required_columns": [None], "rows": []},
    {"batch_id": "x", "required_columns": [], "rows": [], "allowed_statuses": "OK"},
    {"batch_id": "x", "required_columns": [], "rows": [{"amount": float("nan")}]},
    {"batch_id": "x", "required_columns": [], "rows": [{"amount": True}]},
])
def test_rejects_malformed_batch_contract(bad):
    with pytest.raises(ValueError):
        validate_batch(bad)


def test_empty_batch_is_valid_and_passes():
    batch = {"batch_id": "empty", "required_columns": ["id"], "rows": []}
    result = orchestrate(batch)
    assert result["status"] == "PASS"
    assert result["profile"]["row_count"] == 0
