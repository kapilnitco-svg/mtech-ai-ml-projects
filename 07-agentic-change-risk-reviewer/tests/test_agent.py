import pytest
from src.agent import review_change,inspect_change
BASE={"change_id":"CH-42","title":"Update profile page","description":"Improve layout","files":["ui/profile.py"],"tests":["test_profile"]}
def test_low_risk(): assert review_change(BASE)["decision"]=="READY_FOR_STANDARD_REVIEW"
def test_security_hold():
 r=review_change({**BASE,"description":"Change authentication token validation"})
 assert r["risk"]["level"]=="high" and r["human_review_required"]
def test_database_requires_backup():
 r=review_change({**BASE,"files":["migrations/alter_table.sql"]})
 assert any("backup" in x.lower() for x in r["validation_plan"])
def test_missing_tests_hold():
 r=review_change({**BASE,"tests":[]})
 assert r["human_review_required"] and r["validation_plan"][0].startswith("Add tests")
def test_schema_validation():
 with pytest.raises(ValueError): inspect_change({"title":"oops"})
