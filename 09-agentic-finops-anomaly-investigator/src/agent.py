"""Local-first FinOps anomaly investigation with recommendation-only guardrails."""
import argparse
import json
from pathlib import Path

PLAYBOOKS = {
    "compute": ["Inspect idle instances and autoscaling history", "Review recent instance-family or capacity changes"],
    "storage": ["Check retention and lifecycle policies", "Review unexpected data growth"],
    "network": ["Inspect egress and cross-zone transfer changes", "Check traffic spikes and CDN configuration"],
    "database": ["Review provisioned capacity and query volume", "Check backup and replica growth"],
}

def validate_input(data):
    for key in ("period", "budget", "spend"):
        if key not in data:
            raise ValueError(f"Missing required field: {key}")
    if not isinstance(data["budget"], (int, float)) or data["budget"] <= 0:
        raise ValueError("budget must be a positive number")
    if not isinstance(data["spend"], list) or not data["spend"]:
        raise ValueError("spend must be a non-empty list")
    seen = set()
    for row in data["spend"]:
        if not all(k in row for k in ("service", "current", "baseline")):
            raise ValueError("Each spend row needs service, current and baseline")
        if row["service"] in seen or row["baseline"] < 0 or row["current"] < 0:
            raise ValueError("Duplicate service or negative spend value")
        seen.add(row["service"])
    return data

def detect_anomalies(rows, threshold=0.25):
    findings = []
    for row in rows:
        base = row["baseline"]
        delta = row["current"] - base
        pct = (delta / base) if base else (1.0 if row["current"] else 0.0)
        if delta > 0 and pct >= threshold:
            findings.append({"service": row["service"], "current": row["current"],
                "baseline": base, "increase": round(delta, 2),
                "increase_pct": round(pct * 100, 1),
                "severity": "high" if pct >= 0.5 else "medium"})
    return findings

def investigate(data):
    data = validate_input(data)
    total = sum(x["current"] for x in data["spend"])
    anomalies = detect_anomalies(data["spend"])
    plans = []
    for item in anomalies:
        steps = PLAYBOOKS.get(item["service"], ["Compare usage and pricing changes", "Check for unexpected workloads"])
        plans.append({"service": item["service"], "evidence": item, "recommended_checks": steps})
    return {"period": data["period"], "budget": data["budget"], "total_spend": round(total, 2),
        "budget_utilization_pct": round(total / data["budget"] * 100, 1),
        "anomalies": anomalies, "investigation_plans": plans,
        "decision": "REVIEW_REQUIRED" if anomalies or total > data["budget"] else "NO_ANOMALY_FLAGGED",
        "human_approval_required": bool(anomalies) or total > data["budget"],
        "actions_executed": [], "trace": ["intake_validator", "spend_analyzer", "anomaly_detector", "playbook_retriever", "approval_guardrail"]}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(investigate(data), indent=2))
if __name__ == "__main__":
    main()
