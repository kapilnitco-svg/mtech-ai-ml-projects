import pytest

from src.agent import classify_case, draft_case, redact


def test_password_retrieval():
    result = draft_case("I forgot my password and cannot login")
    assert result["knowledge_source"] == "KB-101" and result["route"] == "self_service"


def test_billing_escalates_without_promise():
    result = draft_case("I was charged twice. Please refund me.")
    assert result["route"] == "billing_team" and result["human_review_required"]
    assert "refund" not in result["reply_draft"].lower()


def test_security_overrides_general():
    assert draft_case("My account was hacked")["route"] == "security_specialist"


def test_pii_redacted():
    result = draft_case("Contact person@example.com or +1 555 123 4567")
    assert "person@example.com" not in result["redacted_message"]
    assert "[REDACTED]" in result["redacted_message"]


def test_unknown_escalates():
    result = draft_case("Explain enterprise contract terms")
    assert result["route"] == "human_support" and result["knowledge_source"] is None


def test_outage_classification():
    assert classify_case("service unavailable") == "service_outage"


@pytest.mark.parametrize("message", ["", "   ", None, 42])
def test_rejects_empty_or_non_string_message(message):
    with pytest.raises(ValueError):
        classify_case(message)


def test_redactor_rejects_non_string_input():
    with pytest.raises(ValueError):
        redact(None)


def test_sensitive_security_case_never_self_services():
    result = draft_case("I think fraud happened on my account, email me")
    assert result["route"] == "security_specialist"
    assert result["human_review_required"] is True
    assert "no message was sent" in result["safety_notes"][0].lower()
