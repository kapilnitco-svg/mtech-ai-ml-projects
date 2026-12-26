"""Deterministic multi-step IT incident coordinator with approval-gated actions."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

KNOWLEDGE = [
    {"topic": "database connection pool exhausted", "cause": "Connection pool saturation or leaked connections.", "checks": ["Inspect active connections", "Review recent deploys", "Check pool wait time"]},
    {"topic": "high api latency", "cause": "Downstream dependency latency or resource saturation.", "checks": ["Inspect p95 latency", "Check dependency health", "Review error-rate changes"]},
    {"topic": "service unavailable", "cause": "Service crash, failed deployment, or unhealthy dependency.", "checks": ["Check service health", "Inspect deployment events", "Review dependency status"]},
]
SEVERITY_ORDER = {"low": 1, "medium": 2, "high": 3, "critical": 4}
BLOCKED_ACTIONS = {"restart_production", "delete_data", "disable_security", "rotate_all_credentials"}


def _number(value, field, minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{field} must be a finite number")
    if minimum is not None and value < minimum:
        raise ValueError(f"{field} must be at least {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{field} must be at most {maximum}")
    return float(value)


def classify_incident(incident: dict) -> str:
    if not isinstance(incident, dict):
        raise ValueError("incident must be an object")
    title = incident.get("title", "")
    description = incident.get("description", "")
    if not isinstance(title, str) or not isinstance(description, str):
        raise ValueError("incident title and description must be strings")
    text = f"{title} {description}".lower()
    if any(word in text for word in ("data loss", "security breach", "ransomware")):
        return "critical"
    if any(word in text for word in ("outage", "unavailable", "all users", "production down")):
        return "high"
    if any(word in text for word in ("slow", "latency", "intermittent", "degraded")):
        return "medium"
    return "low"


def search_runbook(query: str) -> dict:
    if not isinstance(query, str):
        raise ValueError("query must be a string")
    query_words = set(query.lower().split())
    ranked = []
    for item in KNOWLEDGE:
        words = set((item["topic"] + " " + item["cause"]).lower().split())
        score = len(query_words & words)
        if score:
            ranked.append((score, item))
    if not ranked:
        return {"topic": "general investigation", "cause": "No close runbook match; investigate with an on-call engineer.", "checks": ["Confirm scope and impact", "Inspect service logs", "Check recent changes"]}
    return max(ranked, key=lambda pair: pair[0])[1]


def read_service_metrics(metrics: dict) -> dict:
    """Validate a local mock metrics snapshot; never contacts production."""
    if not isinstance(metrics, dict):
        raise ValueError("metrics must be an object")
    availability = _number(metrics.get("availability", 99.9), "availability", 0, 100)
    error_rate = _number(metrics.get("error_rate", 0.0), "error_rate", 0)
    latency = _number(metrics.get("p95_latency_ms", 120), "p95_latency_ms", 0)
    return {
        "availability": availability,
        "error_rate": error_rate,
        "p95_latency_ms": int(latency),
    }


def plan_response(incident: dict, metrics: dict) -> dict:
    severity = classify_incident(incident)
    runbook = search_runbook(f"{incident.get('title', '')} {incident.get('description', '')}")
    snapshot = read_service_metrics(metrics)
    recommendations = list(runbook["checks"])
    if snapshot["error_rate"] >= 5:
        recommendations.insert(0, "Correlate error spikes with deployment and dependency events")
    if snapshot["availability"] < 99:
        recommendations.insert(0, "Declare customer-impacting incident and notify the incident commander")
    proposed_action = "collect_diagnostics"
    if severity in {"high", "critical"}:
        proposed_action = "request_on_call_review"
    blocked = proposed_action in BLOCKED_ACTIONS
    return {
        "incident_id": incident.get("id", "UNASSIGNED"),
        "severity": severity,
        "runbook": runbook["topic"],
        "likely_cause": runbook["cause"],
        "metrics": snapshot,
        "recommended_checks": recommendations,
        "proposed_action": proposed_action,
        "approval_required": severity in {"high", "critical"} or proposed_action not in {"collect_diagnostics"},
        "execution_status": "blocked_by_policy" if blocked else "recommendation_only",
        "guardrail_note": "This demo never executes production changes. A human must approve and perform remediation.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="examples/incident.json")
    parser.add_argument("--mode", choices=("deterministic", "llm"), default="deterministic")
    parser.add_argument("--model", default=None, help="Optional OpenAI model override for --mode llm")
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("incident"), dict):
        raise SystemExit("Input must contain an incident object")
    metrics = payload.get("metrics", {})
    if args.mode == "llm":
        from src.llm_planner import plan_incident_with_llm
        result = plan_incident_with_llm(payload["incident"], metrics, model=args.model)
    else:
        result = plan_response(payload["incident"], metrics)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
