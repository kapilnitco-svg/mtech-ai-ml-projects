from src.agent import draft_case,classify_case
def test_password_retrieval():
 r=draft_case("I forgot my password and cannot login")
 assert r["knowledge_source"]=="KB-101" and r["route"]=="self_service"
def test_billing_escalates_without_promise():
 r=draft_case("I was charged twice. Please refund me.")
 assert r["route"]=="billing_team" and r["human_review_required"]
 assert "refund" not in r["reply_draft"].lower()
def test_security_overrides_general():
 assert draft_case("My account was hacked")["route"]=="security_specialist"
def test_pii_redacted():
 r=draft_case("Contact person@example.com or +1 555 123 4567")
 assert "person@example.com" not in r["redacted_message"] and "[REDACTED]" in r["redacted_message"]
def test_unknown_escalates():
 r=draft_case("Explain enterprise contract terms")
 assert r["route"]=="human_support" and r["knowledge_source"] is None
def test_outage_classification(): assert classify_case("service unavailable")=="service_outage"
