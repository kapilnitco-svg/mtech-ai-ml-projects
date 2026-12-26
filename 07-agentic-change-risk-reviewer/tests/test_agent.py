import pytest

from src.agent import inspect_change, review_change

BASE = {"change_id": "CH-42", "title": "Update profile page", "description": "Improve layout",
        "files": ["ui/profile.py"], "tests": ["test_profile"]}


def test_low_risk():
    assert review_change(BASE)["decision"] == "READY_FOR_STANDARD_REVIEW"


def test_security_hold():
    result = review_change({**BASE, "description": "Change authentication token validation"})
    assert result["risk"]["level"] == "high" and result["human_review_required"]


def test_database_requires_backup():
    result = review_change({**BASE, "files": ["migrations/alter_table.sql"]})
    assert any("backup" in item.lower() for item in result["validation_plan"])


def test_missing_tests_hold():
    result = review_change({**BASE, "tests": []})
    assert result["human_review_required"] and result["validation_plan"][0].startswith("Add tests")


def test_schema_validation():
    with pytest.raises(ValueError):
        inspect_change({"title": "oops"})


@pytest.mark.parametrize("field,value", [
    ("change_id", ""), ("title", None), ("description", 42),
    ("files", ["valid.py", None]), ("tests", "test_one"),
])
def test_rejects_malformed_fields(field, value):
    with pytest.raises(ValueError):
        inspect_change({**BASE, field: value})


def test_keyword_matching_avoids_unrelated_substrings():
    result = review_change({**BASE, "title": "Author a help article"})
    assert result["risk"]["level"] == "low"


def test_secret_change_in_file_path_requires_hold():
    result = review_change({**BASE, "files": ["config/secrets_rotation.py"]})
    assert result["risk"]["level"] == "high"
    assert result["decision"] == "HOLD_FOR_HUMAN_REVIEW"
