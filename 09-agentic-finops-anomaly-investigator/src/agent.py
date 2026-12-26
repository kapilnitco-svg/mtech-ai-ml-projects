"""Local-first FinOps anomaly investigation with recommendation-only guardrails."""
import argparse
import json
import math
from pathlib import Path

PLAYBOOKS = {
    "compute": ["Inspect idle instances and autoscaling history", "Review recent instance-family or capacity changes"],
    "storage": ["Check retention and lifecycle policies", "Review unexpected data growth"],
    "network": ["Inspect egress and cross-zone transfer changes", "Check traffic spikes and CDN configuration"],
    "database": ["Review provisioned capacity and query volume", "Check backup and replica growth"],
}


def _finite_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_input(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    for key in ("period", "budget", "spend"):
        if key not in data:
            raise ValueError(f"Missing required field: {key}")
    if not isinstance(data["period"], str) or not data["period"].strip():
        raise ValueError("period must be a non-empty string")
    if not _finite_number(data["budget"]) or data["budget"] <= 0:
        raise ValueError("budget must be a finite positive number")
    if not isinstance(data["spend"], list) or not data["spend"]:
        raise ValueError("spend must be a non-empty list")

    seen = set()
    for index, row in enumerate(data["spend"]):
        if not isinstance(row, dict):
            raise ValueError(f"Spend row {index} must be an object")
        if not all(key in row for key in ("service", "current", "baseline")):
            raise ValueError(f"Spend row {index} needs service, current and baseline")
        service = row["service"]
        if not isinstance(service, str) or not service.strip():
            raise ValueError(f"Spend row {index} service must be a non-empty string")
        if service in seen:
            raise ValueError(f"Duplicate service: {service}")
        for field in ("current", "baseline"):
            value = row[field]
            if not _finite_number(value) or value < 0:
                raise ValueError(f"Spend row {index} {field} must be a finite non-negative number")
        seen.add(service)
    return data


def detect_anomalies(rows, threshold=0.25):
    if not _finite_number(threshold) or threshold < 0:
        raise ValueError("threshold must be a finite non-negative number")
    findings = []
    for row in rows:
        base = row["baseline"]
        current = row["current"]
        delta = current - base
        # A zero baseline has no meaningful percentage denominator. Flag any
        # positive spend, but report the percentage as null instead of inventing 100%.
        pct = delta / base if base else None
        is_anomaly = delta > 0 and (base == 0 or pct >= threshold)
        if is_anomaly:
            severity = "high" if base == 0 or pct >= 0.5 else "medium"
            findings.append({
                "service": row["service"],
                "current": current,
                "baseline": base,
                "increase": round(delta, 2),
                "increase_pct": round(pct * 100, 1) if pct is not None else None,
                "baseline_zero": base == 0,
                "severity": severity,
            })
    return findings


def investigate(data):
    data = validate_input(data)
    total = sum(x["current"] for x in data["spend"])
    anomalies = detect_anomalies(data["spend"])
    plans = []
    for item in anomalies:
        steps = PLAYBOOKS.get(item["service"], ["Compare usage and pricing changes", "Check for unexpected workloads"])
        plans.append({"service": item["service"], "evidence": item, "recommended_checks": steps})
    return {
        "period": data["period"],
        "budget": data["budget"],
        "total_spend": round(total, 2),
        "budget_utilization_pct": round(total / data["budget"] * 100, 1),
        "anomalies": anomalies,
        "investigation_plans": plans,
        "decision": "REVIEW_REQUIRED" if anomalies or total > data["budget"] else "NO_ANOMALY_FLAGGED",
        "human_approval_required": bool(anomalies) or total > data["budget"],
        "actions_executed": [],
        "trace": ["intake_validator", "spend_analyzer", "anomaly_detector", "playbook_retriever", "approval_guardrail"],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(investigate(data), indent=2))


if __name__ == "__main__":
    main()
