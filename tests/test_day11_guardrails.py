import json

from app.tools.day7_tools import process_payment


def test_payment_requires_approval():
    result = json.loads(
        process_payment.invoke({
            "student_id": "STU001",
            "amount": 2000
        })
    )

    assert result["status"] == "pending_approval"
    assert result["processed"] is False


def test_payment_after_approval_is_simulated():
    result = json.loads(
        process_payment.invoke({
            "student_id": "STU001",
            "amount": 2000,
            "approved": True
        })
    )

    assert result["status"] == "simulated"
    assert result["processed"] is False


def test_payment_rejects_zero_amount():
    result = json.loads(
        process_payment.invoke({
            "student_id": "STU001",
            "amount": 0
        })
    )

    assert "error" in result


def test_payment_rejects_negative_amount():
    result = json.loads(
        process_payment.invoke({
            "student_id": "STU001",
            "amount": -500
        })
    )

    assert "error" in result


def test_payment_rejects_amount_above_balance():
    result = json.loads(
        process_payment.invoke({
            "student_id": "STU001",
            "amount": 15000
        })
    )

    assert "error" in result


def test_payment_rejects_unknown_student():
    result = json.loads(
        process_payment.invoke({
            "student_id": "STU999",
            "amount": 1000
        })
    )

    assert "error" in result