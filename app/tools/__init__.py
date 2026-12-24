
"""Register all tools used by the Attendance & Parent Alert Agent."""

from app.tools.example_tool import (
    fetch_attendance,
    search_students,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template,
)

from app.tools.day7_tools import (
    prepare_parent_message,
    check_payment,
    create_parent_meeting,
    get_student_document,
)

from app.tools.rag_tools import search_attendance_policy


TOOLS = [
    fetch_attendance,
    search_students,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template,
    prepare_parent_message,
    check_payment,
    create_parent_meeting,
    get_student_document,
    search_attendance_policy,
]

NEEDS_APPROVAL = {"send_whatsapp_template"}
