
import json

from app.tools.example_tool import (
    fetch_attendance,
    search_students,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template
)


def test_fetch_attendance_success():
    result = json.loads(
        fetch_attendance.invoke({"student_id": "STU001"})
    )

    assert "student" in result
    assert "attendance" in result
    assert "parent" in result
    assert "mentor" in result


def test_fetch_attendance_missing_student():
    result = json.loads(
        fetch_attendance.invoke({"student_id": "STU999"})
    )

    assert result["error"] == "Student not found"


def test_compute_shortfall_critical():
    result = json.loads(
        compute_shortfall.invoke({
            "total_classes": 100,
            "attended_classes": 60
        })
    )

    assert result["attendance_percentage"] == 60.0
    assert result["status"] == "Critical"
    assert result["classes_needed"] == 60


def test_compute_shortfall_warning():
    result = json.loads(
        compute_shortfall.invoke({
            "total_classes": 100,
            "attended_classes": 70
        })
    )

    assert result["status"] == "Warning"
    assert result["classes_needed"] == 20


def test_compute_shortfall_safe():
    result = json.loads(
        compute_shortfall.invoke({
            "total_classes": 100,
            "attended_classes": 80
        })
    )

    assert result["status"] == "Safe"
    assert result["classes_needed"] == 0


def test_compute_shortfall_invalid_total():
    result = json.loads(
        compute_shortfall.invoke({
            "total_classes": 0,
            "attended_classes": 0
        })
    )

    assert "error" in result


def test_draft_parent_alert():
    result = json.loads(
        draft_parent_alert.invoke({"student_id": "STU001"})
    )

    assert "student_id" in result or "message" in result

    if "student_id" in result:
        assert result["approval_required"] is True
        assert result["sent"] is False
        assert "draft_message" in result


def test_draft_alert_missing_student():
    result = json.loads(
        draft_parent_alert.invoke({"student_id": "STU999"})
    )

    assert result["error"] == "Student not found"


def test_send_whatsapp_without_approval():
    result = json.loads(
        send_whatsapp_template.invoke({
            "student_id": "STU001",
            "approved": False
        })
    )

    assert result["status"] == "rejected"
    assert result["sent"] is False


def test_send_whatsapp_with_approval_is_simulated():
    result = json.loads(
        send_whatsapp_template.invoke({
            "student_id": "STU001",
            "approved": True
        })
    )

    assert result["sent"] is False
    assert result["status"] in [
        "simulated",
        "not_required"
    ]
def test_search_students_by_id():
    result = json.loads(
        search_students.invoke({"query": "STU001"})
    )

    assert result["count"] >= 1
    assert any(
        student["student_id"] == "STU001"
        for student in result["results"]
    )


def test_search_students_by_name():
    student_data = json.loads(
        fetch_attendance.invoke({"student_id": "STU001"})
    )

    student_name = student_data["student"]["name"]

    result = json.loads(
        search_students.invoke({"query": student_name})
    )

    assert result["count"] >= 1
    assert any(
        student["student_id"] == "STU001"
        for student in result["results"]
    )


def test_search_students_not_found():
    result = json.loads(
        search_students.invoke({"query": "UNKNOWN_STUDENT"})
    )

    assert result["results"] == []


def test_search_students_empty_query():
    result = json.loads(
        search_students.invoke({"query": ""})
    )

    assert result["error"] == "Search query cannot be empty"