import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.triage import triage_message


client = TestClient(app)


def test_security_and_urgency_raise_priority():
    result = triage_message("Urgent: unauthorized production access suggests a credential leak.")
    assert result["priority"] == "critical"
    assert result["route"] == "security"
    assert result["score"] == 72


def test_neutral_request_routes_to_customer_success():
    result = triage_message("Could you share the onboarding guide for our new teammate?")
    assert result["priority"] == "normal"
    assert result["route"] == "customer-success"


def test_keywords_do_not_match_inside_larger_words():
    result = triage_message("The countdown page needs a minor copy update tomorrow.")

    assert result["priority"] == "normal"
    assert result["route"] == "customer-success"


def test_short_messages_are_rejected():
    with pytest.raises(ValueError, match="message_too_short"):
        triage_message("Help")


def test_api_triage_returns_explainable_result():
    response = client.post(
        "/api/triage",
        json={"message": "Urgent: unauthorized production access suggests a credential leak."},
    )

    assert response.status_code == 200
    assert response.json()["route"] == "security"
    assert response.json()["reasons"]


def test_api_rejects_message_over_limit():
    response = client.post("/api/triage", json={"message": "a" * 4001})

    assert response.status_code == 422
