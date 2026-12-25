"""Agentic data-quality triage over local JSON batches; never mutates source rows."""
import argparse
import json
from pathlib import Path

def validate_batch(batch):
    if not all(k in batch for k in ("batch_id", "required_columns", "rows")):
        raise ValueError("batch_id, required_columns and rows are required")
    if not isinstance(batch["rows"], list) or not isinstance(batch["required_columns"], list):
        raise ValueError("rows and required_columns must be lists")
    if not all(isinstance(r, dict) for r in batch["rows"]):
        raise ValueError("each row must be an object")
    return batch

def profile_batch(batch):
    rows = batch["rows"]
    required = batch["required_columns"]
    nulls = {col: sum(1 for row in rows if row.get(col) in (None, "")) for col in required}
    seen, duplicate_indices = set(), []
    for i, row in enumerate(rows):
        key = json.dumps(row, sort_keys=True, default=str)
        if key in seen:
            duplicate_indices.append(i)
        seen.add(key)
    missing_columns = sorted({col for row in rows for col in required if col not in row})
    return {"row_count":len(rows), "null_counts":nulls, "duplicate_row_indices":duplicate_indices,
            "missing_columns":missing_columns}

def detect_issues(batch, profile):
    issues=[]
    for col,count in profile["null_counts"].items():
        if count: issues.append({"type":"null_values","column":col,"count":count,"severity":"high" if col in ("order_id","customer_id") else "medium"})
    if profile["duplicate_row_indices"]:
        issues.append({"type":"duplicate_rows","indices":profile["duplicate_row_indices"],"severity":"high"})
    if profile["missing_columns"]:
        issues.append({"type":"missing_columns","columns":profile["missing_columns"],"severity":"high"})
    allowed=batch.get("allowed_statuses")
    if allowed is not None:
        bad=[i for i,row in enumerate(batch["rows"]) if row.get("status") not in allowed]
        if bad: issues.append({"type":"enum_drift","column":"status","indices":bad,"severity":"medium"})
    bad_amount=[i for i,row in enumerate(batch["rows"]) if isinstance(row.get("amount"),(int,float)) and row["amount"] < 0]
    if bad_amount: issues.append({"type":"negative_amount","indices":bad_amount,"severity":"high"})
    return issues

def orchestrate(batch):
    batch=validate_batch(batch)
    profile=profile_batch(batch)
    issues=detect_issues(batch,profile)
    proposals=[]
    for issue in issues:
        kind=issue["type"]
        action={"null_values":"Quarantine affected rows and request source correction",
                "duplicate_rows":"Review duplicate keys before deduplication",
                "missing_columns":"Reject batch until schema contract is restored",
                "enum_drift":"Map new values only after data-owner confirmation",
                "negative_amount":"Validate business rules and source transaction"}[kind]
        proposals.append({"issue":kind,"proposed_action":action,"requires_human_approval":True})
    return {"batch_id":batch["batch_id"],"profile":profile,"issues":issues,"remediation_proposals":proposals,
            "status":"QUARANTINE_RECOMMENDED" if any(x["severity"]=="high" for x in issues) else "REVIEW" if issues else "PASS",
            "source_mutated":False,"trace":["schema_agent","profiling_tool","quality_rules_agent","remediation_planner","safety_gate"]}

def main():
    p=argparse.ArgumentParser();p.add_argument("--input",required=True);a=p.parse_args()
    batch=json.loads(Path(a.input).read_text(encoding="utf-8"))
    print(json.dumps(orchestrate(batch),indent=2))
if __name__=="__main__": main()
