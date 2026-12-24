
import pytest
from pydantic import ValidationError

from app.schemas import AgentResponse


def test_success_response():
    response = AgentResponse(
        status="success",
        message="Attendance retrieved successfully.",
        student_id="STU001",
        data={"attendance_percentage": 65}
    )

    assert response.status == "success"
    assert response.student_id == "STU001"
    assert response.data["attendance_percentage"] == 65


def test_pending_approval_response():
    response = AgentResponse(
        status="pending_approval",
        message="Waiting for human approval.",
        student_id="STU001"
    )

    assert response.status == "pending_approval"


def test_error_response():
    response = AgentResponse(
        status="error",
        message="Student record not found."
    )

    assert response.status == "error"
    assert response.student_id is None


def test_invalid_status():
    with pytest.raises(ValidationError):
        AgentResponse(
            status="completed",
            message="Invalid status."
        )


def test_missing_message():
    with pytest.raises(ValidationError):
        AgentResponse(status="success")
