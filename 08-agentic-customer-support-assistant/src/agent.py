"""Privacy-aware support triage, local retrieval and safe reply drafting."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

KB = [
    {"id": "KB-101", "topic": "password_reset", "keywords": ["password", "reset", "login"], "answer": "Use the password reset link on the sign-in page. If it expires, request a new one."},
    {"id": "KB-202", "topic": "billing_refund", "keywords": ["refund", "charged", "billing", "payment"], "answer": "Billing adjustments require an account and transaction review by the billing team."},
    {"id": "KB-303", "topic": "service_outage", "keywords": ["outage", "unavailable", "down", "error"], "answer": "Check the service status page and retry after the incident is marked resolved."},
]
PII = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|\b(?:\+?\d[\d .()-]{7,}\d)\b")


def redact(text):
    if not isinstance(text, str):
        raise ValueError("message must be a string")
    return PII.sub("[REDACTED]", text)


def classify_case(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("message must be a non-empty string")
    lowered = text.lower()
    if any(keyword in lowered for keyword in ("refund", "charged", "billing", "payment")):
        return "billing_refund"
    if any(keyword in lowered for keyword in ("outage", "unavailable", "down", "error")):
        return "service_outage"
    if any(keyword in lowered for keyword in ("password", "reset", "login")):
        return "password_reset"
    return "general"


def retrieve_evidence(topic):
    return next((item for item in KB if item["topic"] == topic), None)


def draft_case(message):
    topic = classify_case(message)
    evidence = retrieve_evidence(topic)
    lowered = message.lower()
    urgent = any(word in lowered for word in ("security breach", "account hacked", "hacked", "fraud"))
    route = (
        "security_specialist" if urgent
        else "billing_team" if topic == "billing_refund"
        else "incident_support" if topic == "service_outage"
        else "self_service" if evidence
        else "human_support"
    )
    reply = (
        "Thanks for contacting support. " + evidence["answer"]
        + " We will not request your password or one-time code."
    ) if evidence else (
        "Thanks for contacting support. A support specialist will review your request and follow up."
    )
    return {
        "category": topic,
        "route": route,
        "redacted_message": redact(message),
        "reply_draft": reply,
        "knowledge_source": evidence["id"] if evidence else None,
        "human_review_required": route != "self_service",
        "safety_notes": [
            "Draft only; no message was sent",
            "No refund or resolution promise made",
            "Customer identifiers redacted from trace",
        ],
        "trace": ["privacy_filter", "triage_agent", "knowledge_retriever", "response_agent", "routing_guardrail"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("message"), str):
        raise SystemExit("Input must contain a message string")
    print(json.dumps(draft_case(payload["message"]), indent=2))


if __name__ == "__main__":
    main()
