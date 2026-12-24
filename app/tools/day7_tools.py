
"""Day 7 demo tools: Messaging, Payments, Calendar and Documents."""

import json
from langchain_core.tools import tool


# Demo payment records
PAYMENTS = {
    "STU001": {"total_fee": 30000, "paid": 20000, "balance": 10000},
    "STU002": {"total_fee": 25000, "paid": 25000, "balance": 0},
    "STU003": {"total_fee": 28000, "paid": 18000, "balance": 10000},
}


@tool
def prepare_parent_message(student_id: str, message: str) -> str:
    """Prepare a parent message without sending it."""

    if not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if not message.strip():
        return json.dumps({"error": "Message cannot be empty"})

    return json.dumps({
        "status": "prepared",
        "student_id": student_id,
        "message": message,
        "sent": False
    })


@tool
def check_payment(student_id: str) -> str:
    """Check demo fee payment details for a student."""

    if not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    payment = PAYMENTS.get(student_id.upper())

    if not payment:
        return json.dumps({"error": "Payment record not found"})

    return json.dumps({
        "student_id": student_id.upper(),
        **payment
    })


@tool
def create_parent_meeting(
    student_id: str,
    meeting_date: str,
    purpose: str
) -> str:
    """Prepare a demo parent meeting event without creating a real event."""

    if not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if not meeting_date.strip():
        return json.dumps({"error": "Meeting date is required"})

    if not purpose.strip():
        return json.dumps({"error": "Meeting purpose is required"})

    return json.dumps({
        "status": "prepared",
        "student_id": student_id,
        "meeting_date": meeting_date,
        "purpose": purpose,
        "calendar_event_created": False
    })


@tool
def get_student_document(student_id: str, document_type: str) -> str:
    """Retrieve demo document information for a student."""

    if not student_id.strip():
        return json.dumps({"error": "Student ID is required"})

    if not document_type.strip():
        return json.dumps({"error": "Document type is required"})

    return json.dumps({
        "status": "demo_lookup",
        "student_id": student_id,
        "document_type": document_type,
        "document_found": False,
        "message": "Demo document lookup completed. No real document was accessed."
    })
