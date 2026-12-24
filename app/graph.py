
"""Graph for the Attendance & Parent Alert Agent."""

from pathlib import Path

from langchain_core.messages import AIMessage, SystemMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode

from app.llm import get_llm
from app.state import AgentState
from app.tools import NEEDS_APPROVAL, TOOLS

SYSTEM_PROMPT = (
    Path(__file__).parent / "prompts" / "system.md"
).read_text(encoding="utf-8")


def build_graph(llm=None, checkpointer=None):

    model = (llm or get_llm()).bind_tools(TOOLS)

    def agent(state: AgentState):
        reply = model.invoke([
            SystemMessage(content=SYSTEM_PROMPT),
            *state["messages"]
        ])
        return {"messages": [reply]}

    def after_agent(state: AgentState):
        last = state["messages"][-1]

        if isinstance(last, AIMessage) and last.tool_calls:
            return "approval"

        return END

    def approval(state: AgentState):
        last = state["messages"][-1]
        calls = last.tool_calls

        risky = [
            call for call in calls
            if call["name"] in NEEDS_APPROVAL
        ]

        if risky and not state.get("approved", False):
            return {"pending_action": risky[0]}

        if risky and state.get("approved", False):
            updated_calls = []

            for call in calls:
                updated = dict(call)
                updated["args"] = dict(call["args"])

                if call["name"] in NEEDS_APPROVAL:
                    updated["args"]["approved"] = True

                updated_calls.append(updated)

            updated_message = last.model_copy(
                update={"tool_calls": updated_calls}
            )

            return {
                "messages": [updated_message],
                "pending_action": None,
                "approved": False
            }

        return {
            "pending_action": None,
            "approved": False
        }

    def after_approval(state: AgentState):
        if state.get("pending_action"):
            return END

        return "tools"

    graph = StateGraph(AgentState)

    graph.add_node("agent", agent)
    graph.add_node("approval", approval)
    graph.add_node("tools", ToolNode(TOOLS))

    graph.add_edge(START, "agent")

    graph.add_conditional_edges(
        "agent",
        after_agent,
        ["approval", END]
    )

    graph.add_conditional_edges(
        "approval",
        after_approval,
        ["tools", END]
    )

    graph.add_edge("tools", "agent")

    return graph.compile(
        checkpointer=checkpointer or MemorySaver()
    )
