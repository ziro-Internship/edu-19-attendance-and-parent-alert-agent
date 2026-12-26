
from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_chat_and_approve():
    response = client.post(
        "/chat",
        json={
            "thread_id": "api1",
            "message": "send alert for STU001"
        }
    )

    assert response.status_code == 200
    assert response.json()["pending_action"]["name"] == "send_whatsapp_template"

    response = client.post(
        "/approve",
        json={
            "thread_id": "api1",
            "approve": True
        }
    )

    assert response.status_code == 200
    assert "No real WhatsApp message was sent" in response.json()["reply"]


def test_chat_rejects_empty_message():
    response = client.post(
        "/chat",
        json={"thread_id": "api2", "message": ""}
    )
    assert response.status_code == 422


def test_chat_rejects_whitespace_message():
    response = client.post(
        "/chat",
        json={"thread_id": "api3", "message": "   "}
    )
    assert response.status_code == 422


def test_chat_rejects_whitespace_thread_id():
    response = client.post(
        "/chat",
        json={"thread_id": "   ", "message": "Hello"}
    )
    assert response.status_code == 422


def test_chat_rejects_message_over_limit():
    response = client.post(
        "/chat",
        json={"thread_id": "api4", "message": "a" * 4001}
    )
    assert response.status_code == 422


def test_approve_rejects_missing_thread():
    response = client.post(
        "/approve",
        json={"thread_id": "missing-thread", "approve": True}
    )
    assert response.status_code == 400


def test_approve_rejects_whitespace_thread_id():
    response = client.post(
        "/approve",
        json={"thread_id": "   ", "approve": True}
    )
    assert response.status_code == 422


def test_approve_rejects_invalid_boolean():
    response = client.post(
        "/approve",
        json={"thread_id": "api5", "approve": "maybe"}
    )
    assert response.status_code == 422
