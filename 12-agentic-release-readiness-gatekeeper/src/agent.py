"""Release-readiness review planner. It never deploys or changes environments."""
from __future__ import annotations
import argparse,json
from pathlib import Path

ALLOWED={"passed","failed","pending","skipped"}
REQUIRED=("unit_tests","security_scan","migration_review","rollback_plan","owner_approval")

def validate_manifest(data):
    errors=[]
    for key in ("release_id","service","environment","checks","change"):
        if key not in data: errors.append(f"missing:{key}")
    if "checks" in data:
        for name in REQUIRED:
            if name not in data["checks"]: errors.append(f"missing_check:{name}")
            elif data["checks"][name].get("status") not in ALLOWED: errors.append(f"invalid_status:{name}")
    return errors

def evaluate_checks(checks):
    blockers, warnings = [], []
    for name in REQUIRED:
        item=checks.get(name,{})
        status=item.get("status","missing")
        if status=="failed": blockers.append(f"{name}:failed")
        elif status in {"pending","skipped","missing"}: blockers.append(f"{name}:{status}")
    scan=checks.get("security_scan",{})
    if scan.get("critical",0)>0: blockers.append("security_scan:critical_findings")
    elif scan.get("high",0)>0: warnings.append("security_scan:high_findings")
    return blockers,warnings

def retrieve_release_policy(environment):
    return {
        "production":["All required checks passed","No unresolved critical security findings","Named owner approval recorded","Rollback plan available"],
        "staging":["Tests passed","Security findings reviewed","Rollback procedure documented"]
    }.get(environment,["Confirm environment policy with release owner"])

def review_release(data):
    errors=validate_manifest(data)
    if errors: return {"release_id":data.get("release_id","unknown"),"status":"invalid_manifest","errors":errors,"deployment_executed":False}
    blockers,warnings=evaluate_checks(data["checks"])
    change=data["change"]
    if change.get("database_migration"): warnings.append("database_migration_requires_compatibility_review")
    if change.get("breaking_api_change"): blockers.append("breaking_api_change_requires_consumer_signoff")
    policy=retrieve_release_policy(data["environment"])
    ready=not blockers
    return {
        "release_id":data["release_id"],"service":data["service"],"environment":data["environment"],
        "decision":"ready_for_human_release_approval" if ready else "hold_release",
        "blockers":blockers,"warnings":warnings,"policy_checklist":policy,
        "route":"release_manager" if blockers or warnings else "service_owner",
        "human_approval_required":True,"deployment_executed":False
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",default="examples/release.json")
    args=p.parse_args()
    print(json.dumps(review_release(json.loads(Path(args.input).read_text())),indent=2))
if __name__=="__main__":main()
