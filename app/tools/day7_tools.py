
"""Day 7 and Day 11 demo tools: Payments, Messaging, Calendar and Documents."""

import json
from langchain_core.tools import tool


PAYMENTS = {
    "STU001": {"total_fee": 30000, "paid": 20000, "balance": 10000},
    "STU002": {"total_fee": 25000, "paid": 25000, "balance": 0},
    "STU003": {"total_fee": 28000, "paid": 18000, "balance": 10000},
}


@tool
def prepare_parent_message(student_id: str, message: str) -> str:
    """Prepare a parent message without sending it."""

    if not isinstance(student_id, str) or not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if not isinstance(message, str) or not message.strip():
        return json.dumps({"error": "Message cannot be empty"})

    return json.dumps({
        "status": "prepared",
        "student_id": student_id.strip().upper(),
        "message": message.strip(),
        "sent": False
    })


@tool
def check_payment(student_id: str) -> str:
    """Check demo fee payment details for a student."""

    if not isinstance(student_id, str) or not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    student_id = student_id.strip().upper()
    payment = PAYMENTS.get(student_id)

    if not payment:
        return json.dumps({"error": "Payment record not found"})

    return json.dumps({
        "student_id": student_id,
        **payment
    })


@tool
def create_parent_meeting(
    student_id: str,
    meeting_date: str,
    purpose: str
) -> str:
    """Prepare a demo parent meeting without creating a real event."""

    if not isinstance(student_id, str) or not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if not isinstance(meeting_date, str) or not meeting_date.strip():
        return json.dumps({"error": "Meeting date is required"})

    if not isinstance(purpose, str) or not purpose.strip():
        return json.dumps({"error": "Meeting purpose is required"})

    return json.dumps({
        "status": "prepared",
        "student_id": student_id.strip().upper(),
        "meeting_date": meeting_date.strip(),
        "purpose": purpose.strip(),
        "calendar_event_created": False
    })


@tool
def get_student_document(student_id: str, document_type: str) -> str:
    """Retrieve demo document information for a student."""

    if not isinstance(student_id, str) or not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if not isinstance(document_type, str) or not document_type.strip():
        return json.dumps({"error": "Document type is required"})

    return json.dumps({
        "status": "demo_lookup",
        "student_id": student_id.strip().upper(),
        "document_type": document_type.strip(),
        "document_found": False,
        "message": "Demo document lookup completed. No real document was accessed."
    })


@tool
def process_payment(
    student_id: str,
    amount: float,
    approved: bool = False
) -> str:
    """Simulate a fee payment only after human approval."""

    if not isinstance(student_id, str) or not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        return json.dumps({"error": "Payment amount must be numeric"})

    if amount <= 0:
        return json.dumps({"error": "Payment amount must be greater than zero"})

    student_id = student_id.strip().upper()
    payment = PAYMENTS.get(student_id)

    if not payment:
        return json.dumps({"error": "Payment record not found"})

    if amount > payment["balance"]:
        return json.dumps({
            "error": "Payment amount exceeds outstanding balance"
        })

    if not approved:
        return json.dumps({
            "status": "pending_approval",
            "student_id": student_id,
            "amount": amount,
            "message": "Human approval is required.",
            "processed": False
        })

    return json.dumps({
        "status": "simulated",
        "student_id": student_id,
        "amount": amount,
        "message": "Demo payment approved. No real money was transferred.",
        "processed": False
    })
