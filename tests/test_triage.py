import pytest

from app.triage import triage_message


def test_security_and_urgency_raise_priority():
    result = triage_message("Urgent: unauthorized production access suggests a credential leak.")
    assert result["priority"] == "critical"
    assert result["route"] == "security"
    assert result["score"] == 72


def test_neutral_request_routes_to_customer_success():
    result = triage_message("Could you share the onboarding guide for our new teammate?")
    assert result["priority"] == "normal"
    assert result["route"] == "customer-success"


def test_short_messages_are_rejected():
    with pytest.raises(ValueError, match="message_too_short"):
        triage_message("Help")
