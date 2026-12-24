"""Privacy-aware support triage, local retrieval and safe reply drafting."""
import argparse,json,re
from pathlib import Path
KB=[{"id":"KB-101","topic":"password_reset","keywords":["password","reset","login"],"answer":"Use the password reset link on the sign-in page. If it expires, request a new one."},{"id":"KB-202","topic":"billing_refund","keywords":["refund","charged","billing","payment"],"answer":"Billing adjustments require an account and transaction review by the billing team."},{"id":"KB-303","topic":"service_outage","keywords":["outage","unavailable","down","error"],"answer":"Check the service status page and retry after the incident is marked resolved."}]
PII=re.compile(r"[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}|\\b(?:\\+?\\d[\\d .()-]{7,}\\d)\\b")
def redact(text): return PII.sub("[REDACTED]",text)
def classify_case(text):
 t=text.lower()
 if any(k in t for k in ("refund","charged","billing","payment")): return "billing_refund"
 if any(k in t for k in ("outage","unavailable","down","error")): return "service_outage"
 if any(k in t for k in ("password","reset","login")): return "password_reset"
 return "general"
def retrieve_evidence(topic): return next((x for x in KB if x["topic"]==topic),None)
def draft_case(message):
 topic=classify_case(message); evidence=retrieve_evidence(topic)
 urgent=any(w in message.lower() for w in ("security breach","account hacked","hacked","fraud"))
 route="security_specialist" if urgent else "billing_team" if topic=="billing_refund" else "incident_support" if topic=="service_outage" else "self_service" if evidence else "human_support"
 reply=("Thanks for contacting support. "+evidence["answer"]+" We will not request your password or one-time code.") if evidence else "Thanks for contacting support. A support specialist will review your request and follow up."
 return {"category":topic,"route":route,"redacted_message":redact(message),"reply_draft":reply,"knowledge_source":evidence["id"] if evidence else None,"human_review_required":route!="self_service","safety_notes":["Draft only; no message was sent","No refund or resolution promise made","Customer identifiers redacted from trace"],"trace":["privacy_filter","triage_agent","knowledge_retriever","response_agent","routing_guardrail"]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--input",required=True);a=p.parse_args();d=json.loads(Path(a.input).read_text());print(json.dumps(draft_case(d["message"]),indent=2))
if __name__=="__main__": main()
