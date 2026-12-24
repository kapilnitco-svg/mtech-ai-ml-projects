"""Agentic change-risk review using deterministic specialist stages."""
import argparse,json,re
from pathlib import Path
RULES=[("security",r"auth|password|token|permission|secret|crypto","high"),("database",r"migration|schema|drop table|alter table|index","high"),("deployment",r"deploy|rollback|config|environment","medium")]
def inspect_change(c):
    missing=[k for k in ("change_id","title","description","files","tests") if k not in c]
    if missing: raise ValueError("Missing required fields: "+", ".join(missing))
    if not isinstance(c["files"],list) or not isinstance(c["tests"],list): raise ValueError("files and tests must be lists")
    return c
def assess_risk(c):
    value=" ".join([c["title"],c["description"],*map(str,c["files"])])
    findings=[{"area":a,"severity":s,"matched":re.findall(p,value,re.I)} for a,p,s in RULES if re.search(p,value,re.I)]
    level="high" if any(x["severity"]=="high" for x in findings) else "medium" if findings else "low"
    return {"level":level,"findings":findings}
def review_change(raw):
    c=inspect_change(raw); risk=assess_risk(c)
    checks=["Run listed automated tests","Review service health after release","Confirm rollback owner and recovery window"]
    if risk["level"]=="high": checks += ["Require security/database owner review","Verify backup and rollback procedure"]
    if not c["tests"]: checks.insert(0,"Add tests covering changed behavior before release")
    hold=risk["level"]=="high" or not c["tests"]
    return {"change_id":str(c["change_id"]),"title":c["title"],"risk":risk,"validation_plan":checks,"human_review_required":hold,"decision":"HOLD_FOR_HUMAN_REVIEW" if hold else "READY_FOR_STANDARD_REVIEW","execution":"not_performed","trace":["intake_agent","risk_agent","validation_planner","safety_gate"]}
def main():
    p=argparse.ArgumentParser();p.add_argument("--input",required=True);a=p.parse_args()
    print(json.dumps(review_change(json.loads(Path(a.input).read_text())),indent=2))
if __name__=="__main__": main()
