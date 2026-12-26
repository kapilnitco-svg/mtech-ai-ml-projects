import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from agent import validate_alert, correlate_indicator, triage

def test_alert_schema_rejects_missing_fields():
    assert "missing:asset" in validate_alert({"id":"x"})

def test_indicator_match_is_local():
    feed=[{"indicator":"203.0.113.8","confidence":"high"}]
    assert correlate_indicator("203.0.113.8",feed)["confidence"]=="high"

def test_high_confidence_indicator_escalates():
    alert={"id":"a","source":"edr","asset":"host1","event":"suspicious_process","indicator":"203.0.113.8","count":1,"criticality":"medium"}
    result=triage([alert],[{"indicator":"203.0.113.8","confidence":"high"}])["alerts"][0]
    assert result["priority"]=="critical"
    assert result["approval_required"] is True

def test_duplicate_alert_id_is_not_processed_twice():
    a={"id":"a","source":"edr","asset":"host1","event":"other","count":1,"criticality":"low"}
    result=triage([a,a],[])["alerts"]
    assert result[1]["status"]=="duplicate"

def test_unknown_event_gets_fallback_playbook():
    a={"id":"a","source":"edr","asset":"host1","event":"new_event","count":1,"criticality":"low"}
    assert "Collect relevant logs" in triage([a],[])["alerts"][0]["playbook"]

def test_no_containment_is_ever_executed():
    a={"id":"a","source":"edr","asset":"host1","event":"malware_execution","count":1,"criticality":"critical"}
    result=triage([a],[])["alerts"][0]
    assert result["containment_executed"] is False
