
from app.graph import SYSTEM_PROMPT
from app.schemas import AgentResponse
from app.tools import TOOLS, NEEDS_APPROVAL


def test_system_prompt_contains_agent_role():
    assert "Attendance & Parent Alert Assistant" in SYSTEM_PROMPT
    assert "Never invent" in SYSTEM_PROMPT


def test_all_tools_are_registered():
    tool_names = [tool.name for tool in TOOLS]

    assert len(tool_names) == 10
    assert "fetch_attendance" in tool_names
    assert "check_payment" in tool_names
    assert "prepare_parent_message" in tool_names
    assert "create_parent_meeting" in tool_names
    assert "get_student_document" in tool_names


def test_whatsapp_requires_approval():
    assert "send_whatsapp_template" in NEEDS_APPROVAL


def test_structured_response_json_serialization():
    response = AgentResponse(
        status="success",
        message="Attendance retrieved successfully.",
        student_id="STU001",
        data={"attendance_percentage": 65}
    )

    json_data = response.model_dump_json()
    restored = AgentResponse.model_validate_json(json_data)

    assert restored.status == "success"
    assert restored.student_id == "STU001"
    assert restored.data["attendance_percentage"] == 65
