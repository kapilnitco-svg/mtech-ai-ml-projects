"""Agentic change-risk review using deterministic specialist stages."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

RULES = [
    ("security", r"\b(?:auth|authentication|password|token|permission|secrets?|crypto|encryption)\b", "high"),
    ("database", r"\b(?:migration|schema|drop table|alter table|index)\b", "high"),
    ("deployment", r"\b(?:deploy|rollback|config|environment|release)\b", "medium"),
]


def inspect_change(change):
    if not isinstance(change, dict):
        raise ValueError("change request must be an object")
    missing = [key for key in ("change_id", "title", "description", "files", "tests") if key not in change]
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))
    for field in ("change_id", "title", "description"):
        if not isinstance(change[field], str) or not change[field].strip():
            raise ValueError(f"{field} must be a non-empty string")
    for field in ("files", "tests"):
        if not isinstance(change[field], list) or not all(isinstance(x, str) and x.strip() for x in change[field]):
            raise ValueError(f"{field} must be a list of non-empty strings")
    return change


def assess_risk(change):
    value = " ".join([change["title"], change["description"], *change["files"]])
    value = re.sub(r"[_./-]+", " ", value)
    findings = [
        {"area": area, "severity": severity, "matched": re.findall(pattern, value, re.I)}
        for area, pattern, severity in RULES
        if re.search(pattern, value, re.I)
    ]
    level = "high" if any(item["severity"] == "high" for item in findings) else "medium" if findings else "low"
    return {"level": level, "findings": findings}


def review_change(raw):
    change = inspect_change(raw)
    risk = assess_risk(change)
    checks = ["Run listed automated tests", "Review service health after release", "Confirm rollback owner and recovery window"]
    if risk["level"] == "high":
        checks += ["Require security/database owner review", "Verify backup and rollback procedure"]
    if not change["tests"]:
        checks.insert(0, "Add tests covering changed behavior before release")
    hold = risk["level"] == "high" or not change["tests"]
    return {
        "change_id": change["change_id"],
        "title": change["title"],
        "risk": risk,
        "validation_plan": checks,
        "human_review_required": hold,
        "decision": "HOLD_FOR_HUMAN_REVIEW" if hold else "READY_FOR_STANDARD_REVIEW",
        "execution": "not_performed",
        "trace": ["intake_agent", "risk_agent", "validation_planner", "safety_gate"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(review_change(payload), indent=2))


if __name__ == "__main__":
    main()
