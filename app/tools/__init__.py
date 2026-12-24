from app.tools.example_tool import (
    fetch_attendance,
    search_students,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template
)

from app.tools.day7_tools import (
    prepare_parent_message,
    check_payment,
    create_parent_meeting,
    get_student_document
)

TOOLS = [
    fetch_attendance,
    search_students,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template,
    prepare_parent_message,
    check_payment,
    create_parent_meeting,
    get_student_document
]

NEEDS_APPROVAL = {"send_whatsapp_template"}