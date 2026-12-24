
from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_chat_and_approve():
    response = client.post(
        "/chat",
        json={
            "thread_id": "api1",
            "message": "send alert for STU001"
        }
    ).json()

    assert response["pending_action"]["name"] == "send_whatsapp_template"

    response = client.post(
        "/approve",
        json={
            "thread_id": "api1",
            "approve": True
        }
    ).json()

    assert "No real WhatsApp message was sent" in response["reply"]
