
import os
import re
import uuid

from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    ToolMessage
)


class OfflineLLM:
    """Rule-based model for testing the attendance agent."""

    def bind_tools(self, _tools):
        return self

    def invoke(self, messages: list[BaseMessage]) -> AIMessage:
        last = messages[-1]

        # Respond after a tool has executed
        if isinstance(last, ToolMessage):
            return AIMessage(
                content=f"Here is what I found: {last.content}"
            )

        text = last.content if isinstance(last, HumanMessage) else ""
        text = str(text)

        # Attendance lookup
        attendance = re.search(
            r"(?:attendance|check|fetch)\s+(STU\d+)",
            text,
            re.I
        )

        if attendance:
            return _call(
                "fetch_attendance",
                {
                    "student_id": attendance.group(1).upper()
                }
            )

        # WhatsApp alert request
        alert = re.search(
            r"(?:send|message)\s+(?:alert\s+for\s+)?(STU\d+)",
            text,
            re.I
        )

        if alert:
            return _call(
                "send_whatsapp_template",
                {
                    "student_id": alert.group(1).upper(),
                    "approved": False
                }
            )

        # Payment request
        payment = re.search(
            r"pay\s+(?:fee\s+)?(?:for\s+)?(STU\d+)\s+(?:amount\s+)?(\d+(?:\.\d+)?)",
            text,
            re.I
        )

        if payment:
            return _call(
                "process_payment",
                {
                    "student_id": payment.group(1).upper(),
                    "amount": float(payment.group(2)),
                    "approved": False
                }
            )

        return AIMessage(
            content="Try 'attendance STU001', "
                    "'send alert for STU001', or "
                    "'pay fee for STU001 2000'."
        )


def _call(name: str, args: dict) -> AIMessage:
    return AIMessage(
        content="",
        tool_calls=[{
            "name": name,
            "args": args,
            "id": f"call_{uuid.uuid4().hex[:8]}"
        }]
    )


def get_llm():
    model = os.getenv("LLM_MODEL", "").strip()

    if not model:
        return OfflineLLM()

    from langchain.chat_models import init_chat_model

    return init_chat_model(model, temperature=0)
