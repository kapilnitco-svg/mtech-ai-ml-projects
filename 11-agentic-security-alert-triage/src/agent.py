"""Local, deterministic security-alert triage workflow. No live blocking or containment."""
from __future__ import annotations
import argparse, json
from pathlib import Path

def validate_alert(alert):
    required = ("id", "source", "asset", "event", "count", "criticality")
    missing = [key for key in required if key not in alert]
    if missing: return [f"missing:{key}" for key in missing]
    if not isinstance(alert["count"], int) or alert["count"] < 0: return ["invalid:count"]
    if alert["criticality"] not in {"low", "medium", "high", "critical"}: return ["invalid:criticality"]
    return []

def correlate_indicator(indicator, feed):
    return next((item for item in feed if indicator and item.get("indicator") == indicator), None)

def score_alert(alert, intel):
    score = {"low": 1, "medium": 2, "high": 3, "critical": 4}[alert["criticality"]]
    if alert["event"] in {"suspicious_process", "malware_execution"}: score += 2
    if alert["event"] == "failed_login_burst" and alert["count"] >= 10: score += 1
    if intel:
        score += 2 if intel.get("confidence") == "high" else 1
    return min(score, 5)

def retrieve_playbook(event):
    playbooks = {
        "suspicious_process": ["Preserve endpoint telemetry", "Check process lineage and hash reputation", "Escalate to endpoint analyst"],
        "repeated_connection": ["Review destination and connection pattern", "Check firewall and proxy logs", "Escalate if corroborated"],
        "failed_login_burst": ["Review identity sign-in history", "Check MFA and impossible-travel signals", "Contact identity operations"],
    }
    return playbooks.get(event, ["Collect relevant logs", "Validate affected asset", "Escalate to security analyst"])

def triage(alerts, feed):
    results, seen = [], set()
    for alert in alerts:
        errors = validate_alert(alert)
        if errors:
            results.append({"alert_id": alert.get("id", "unknown"), "status": "rejected", "errors": errors})
            continue
        if alert["id"] in seen:
            results.append({"alert_id": alert["id"], "status": "duplicate", "recommendation": "link to original alert"})
            continue
        seen.add(alert["id"])
        intel = correlate_indicator(alert.get("indicator", ""), feed)
        score = score_alert(alert, intel)
        results.append({
            "alert_id": alert["id"], "asset": alert["asset"], "risk_score": score,
            "priority": "critical" if score >= 5 else "high" if score >= 4 else "medium" if score >= 3 else "low",
            "intel_match": intel, "playbook": retrieve_playbook(alert["event"]),
            "route": "security_analyst_review" if score >= 3 else "monitor_queue",
            "approval_required": score >= 4, "containment_executed": False
        })
    return {"processed": len(results), "alerts": results, "safety": "recommendations_only_no_containment"}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--alerts", default="examples/alerts.json")
    parser.add_argument("--feed", default="examples/ioc_feed.json")
    args=parser.parse_args()
    alerts=json.loads(Path(args.alerts).read_text())
    feed=json.loads(Path(args.feed).read_text())
    print(json.dumps(triage(alerts,feed),indent=2))
if __name__=="__main__": main()
