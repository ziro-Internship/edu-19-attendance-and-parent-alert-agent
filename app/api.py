"""HTTP API for your agent (Day 12). Run: uvicorn app.api:app --reload"""

from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field

from app.graph import build_graph

load_dotenv()
app = FastAPI(title="Attendance & Parent Alert Agent")

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

graph = build_graph()


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


class ChatIn(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=4000)


class ApproveIn(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)
    approve: bool


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/chat")
def chat(body: ChatIn):
    out = graph.invoke({"messages": [HumanMessage(content=body.message)]}, {"configurable": {"thread_id": body.thread_id}})
    return {"reply": out["messages"][-1].content, "pending_action": out.get("pending_action")}


@app.post("/approve")
def approve(body: ApproveIn):
    config = {"configurable": {"thread_id": body.thread_id}}
    if not body.approve:
        graph.update_state(config, {"pending_action": None})
        return {"reply": "Okay, I won't do that.", "pending_action": None}
    # Run the waiting tool call, then let the agent answer.
    graph.update_state(config, {"approved": True}, as_node="agent")
    out = graph.invoke(None, config)
    return {"reply": out["messages"][-1].content, "pending_action": out.get("pending_action")}
