import json

from app.tools.day7_tools import (
    prepare_parent_message,
    check_payment,
    create_parent_meeting,
    get_student_document
)


def test_prepare_parent_message():
    result = json.loads(
        prepare_parent_message.invoke({
            "student_id": "STU001",
            "message": "Attendance is below 75%"
        })
    )
    assert result["status"] == "prepared"
    assert result["sent"] is False


def test_prepare_empty_message():
    result = json.loads(
        prepare_parent_message.invoke({
            "student_id": "STU001",
            "message": ""
        })
    )
    assert "error" in result


def test_check_payment():
    result = json.loads(
        check_payment.invoke({"student_id": "STU001"})
    )
    assert result["total_fee"] == 30000
    assert result["paid"] == 20000
    assert result["balance"] == 10000


def test_payment_not_found():
    result = json.loads(
        check_payment.invoke({"student_id": "STU999"})
    )
    assert "error" in result


def test_create_parent_meeting():
    result = json.loads(
        create_parent_meeting.invoke({
            "student_id": "STU001",
            "meeting_date": "2026-12-28",
            "purpose": "Attendance discussion"
        })
    )
    assert result["status"] == "prepared"
    assert result["calendar_event_created"] is False


def test_empty_meeting_date():
    result = json.loads(
        create_parent_meeting.invoke({
            "student_id": "STU001",
            "meeting_date": "",
            "purpose": "Attendance discussion"
        })
    )
    assert "error" in result


def test_get_student_document():
    result = json.loads(
        get_student_document.invoke({
            "student_id": "STU001",
            "document_type": "attendance_report"
        })
    )
    assert result["status"] == "demo_lookup"
    assert result["document_found"] is False


def test_empty_document_type():
    result = json.loads(
        get_student_document.invoke({
            "student_id": "STU001",
            "document_type": ""
        })
    )
    assert "error" in result