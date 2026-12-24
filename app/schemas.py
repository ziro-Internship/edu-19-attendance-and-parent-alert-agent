
from typing import Any, Literal

from pydantic import BaseModel, Field


class AgentResponse(BaseModel):
    """Standard structured response from the attendance agent."""

    status: Literal[
        "success",
        "pending_approval",
        "error",
        "info"
    ] = Field(description="Status of the agent response")

    message: str = Field(
        description="Short explanation for the user"
    )

    student_id: str | None = Field(
        default=None,
        description="Student ID related to the response"
    )

    data: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional structured information"
    )
