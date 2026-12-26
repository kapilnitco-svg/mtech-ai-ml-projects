import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from agent import validate_manifest, review_release

def valid():
    return {"release_id":"r1","service":"api","environment":"production",
    "checks":{"unit_tests":{"status":"passed","coverage":90},"security_scan":{"status":"passed","critical":0,"high":0},"migration_review":{"status":"passed"},"rollback_plan":{"status":"passed"},"owner_approval":{"status":"passed"}},
    "change":{"database_migration":False,"breaking_api_change":False,"files_changed":3}}

def test_complete_manifest_has_no_schema_errors():
    assert validate_manifest(valid())==[]

def test_pending_owner_approval_holds_release():
    d=valid(); d["checks"]["owner_approval"]["status"]="pending"
    assert review_release(d)["decision"]=="hold_release"

def test_critical_security_finding_blocks_release():
    d=valid(); d["checks"]["security_scan"]["critical"]=1
    assert "security_scan:critical_findings" in review_release(d)["blockers"]

def test_breaking_api_change_requires_consumer_signoff():
    d=valid(); d["change"]["breaking_api_change"]=True
    assert "breaking_api_change_requires_consumer_signoff" in review_release(d)["blockers"]

def test_database_migration_adds_warning():
    d=valid(); d["change"]["database_migration"]=True
    assert "database_migration_requires_compatibility_review" in review_release(d)["warnings"]

def test_release_is_never_deployed_by_agent():
    assert review_release(valid())["deployment_executed"] is False
