"""Data-quality triage over local JSON batches; source rows are never mutated."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def validate_batch(batch):
    if not isinstance(batch, dict):
        raise ValueError("batch must be an object")
    if not all(key in batch for key in ("batch_id", "required_columns", "rows")):
        raise ValueError("batch_id, required_columns and rows are required")
    if not isinstance(batch["batch_id"], str) or not batch["batch_id"].strip():
        raise ValueError("batch_id must be a non-empty string")
    required = batch["required_columns"]
    rows = batch["rows"]
    if not isinstance(required, list) or not all(isinstance(col, str) and col.strip() for col in required):
        raise ValueError("required_columns must be a list of non-empty strings")
    if len(required) != len(set(required)):
        raise ValueError("required_columns must not contain duplicates")
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError("rows must be a list of objects")
    if "allowed_statuses" in batch:
        allowed = batch["allowed_statuses"]
        if not isinstance(allowed, list) or not all(isinstance(item, str) for item in allowed):
            raise ValueError("allowed_statuses must be a list of strings")
    for index, row in enumerate(rows):
        amount = row.get("amount")
        if amount is not None and "amount" in row:
            if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount):
                raise ValueError(f"row {index} amount must be a finite number")
    return batch


def profile_batch(batch):
    rows = batch["rows"]
    required = batch["required_columns"]
    nulls = {col: sum(1 for row in rows if row.get(col) in (None, "")) for col in required}
    seen, duplicate_indices = set(), []
    for index, row in enumerate(rows):
        key = json.dumps(row, sort_keys=True, default=str)
        if key in seen:
            duplicate_indices.append(index)
        seen.add(key)
    missing_columns = sorted({col for row in rows for col in required if col not in row})
    return {
        "row_count": len(rows),
        "null_counts": nulls,
        "duplicate_row_indices": duplicate_indices,
        "missing_columns": missing_columns,
    }


def detect_issues(batch, profile):
    issues = []
    for column, count in profile["null_counts"].items():
        if count:
            issues.append({
                "type": "null_values",
                "column": column,
                "count": count,
                "severity": "high" if column in ("order_id", "customer_id") else "medium",
            })
    if profile["duplicate_row_indices"]:
        issues.append({"type": "duplicate_rows", "indices": profile["duplicate_row_indices"], "severity": "high"})
    if profile["missing_columns"]:
        issues.append({"type": "missing_columns", "columns": profile["missing_columns"], "severity": "high"})
    allowed = batch.get("allowed_statuses")
    if allowed is not None:
        bad = [index for index, row in enumerate(batch["rows"]) if row.get("status") not in allowed]
        if bad:
            issues.append({"type": "enum_drift", "column": "status", "indices": bad, "severity": "medium"})
    bad_amount = [
        index for index, row in enumerate(batch["rows"])
        if isinstance(row.get("amount"), (int, float)) and not isinstance(row.get("amount"), bool)
        and row["amount"] < 0
    ]
    if bad_amount:
        issues.append({"type": "negative_amount", "indices": bad_amount, "severity": "high"})
    return issues


def orchestrate(batch):
    batch = validate_batch(batch)
    profile = profile_batch(batch)
    issues = detect_issues(batch, profile)
    proposals = []
    for issue in issues:
        kind = issue["type"]
        action = {
            "null_values": "Quarantine affected rows and request source correction",
            "duplicate_rows": "Review duplicate keys before deduplication",
            "missing_columns": "Reject batch until schema contract is restored",
            "enum_drift": "Map new values only after data-owner confirmation",
            "negative_amount": "Validate business rules and source transaction",
        }[kind]
        proposals.append({"issue": kind, "proposed_action": action, "requires_human_approval": True})
    return {
        "batch_id": batch["batch_id"],
        "profile": profile,
        "issues": issues,
        "remediation_proposals": proposals,
        "status": "QUARANTINE_RECOMMENDED" if any(item["severity"] == "high" for item in issues) else "REVIEW" if issues else "PASS",
        "source_mutated": False,
        "trace": ["schema_agent", "profiling_tool", "quality_rules_agent", "remediation_planner", "safety_gate"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    batch = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(orchestrate(batch), indent=2))


if __name__ == "__main__":
    main()
