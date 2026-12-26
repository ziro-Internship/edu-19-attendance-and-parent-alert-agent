
"""HTTP API for your agent. Run: uvicorn app.api:app --reload"""

from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field, field_validator

from app.graph import build_graph

load_dotenv()

app = FastAPI(title="Attendance & Parent Alert Agent")

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

graph = build_graph()


class ChatIn(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=4000)

    @field_validator("thread_id", "message")
    @classmethod
    def reject_whitespace_only(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("This field cannot contain only spaces.")
        return value


class ApproveIn(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)
    approve: bool

    @field_validator("thread_id")
    @classmethod
    def reject_whitespace_only(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Thread ID cannot contain only spaces.")
        return value


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/chat")
def chat(body: ChatIn):
    config = {"configurable": {"thread_id": body.thread_id}}

    try:
        out = graph.invoke(
            {"messages": [HumanMessage(content=body.message)]},
            config
        )

        return {
            "reply": out["messages"][-1].content,
            "pending_action": out.get("pending_action")
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="The agent could not process your request. Please try again."
        )


@app.post("/approve")
def approve(body: ApproveIn):
    config = {"configurable": {"thread_id": body.thread_id}}

    try:
        state = graph.get_state(config)

        if not state.values or not state.values.get("pending_action"):
            raise HTTPException(
                status_code=400,
                detail="There is no pending action to approve or reject."
            )

        if not body.approve:
            graph.update_state(config, {"pending_action": None})
            return {
                "reply": "Okay, I won't do that.",
                "pending_action": None
            }

        graph.update_state(config, {"approved": True}, as_node="agent")
        out = graph.invoke(None, config)

        return {
            "reply": out["messages"][-1].content,
            "pending_action": out.get("pending_action")
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="The approval request could not be processed. Please try again."
        )
