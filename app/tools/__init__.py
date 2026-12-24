from app.tools.example_tool import (
    fetch_attendance,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template
)

TOOLS = [
    fetch_attendance,
    compute_shortfall,
    draft_parent_alert,
    send_whatsapp_template
]

NEEDS_APPROVAL = {"send_whatsapp_template"}
