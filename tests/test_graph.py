
from langchain_core.messages import HumanMessage

from app.graph import build_graph
from app.llm import OfflineLLM


def run(graph, thread, text):
    return graph.invoke(
        {"messages": [HumanMessage(content=text)]},
        {"configurable": {"thread_id": thread}}
    )


def test_lookup_runs_end_to_end():
    out = run(
        build_graph(OfflineLLM()),
        "t1",
        "attendance STU001"
    )

    assert "Here is what I found" in out["messages"][-1].content
    assert not out.get("pending_action")


def test_risky_tool_waits_for_approval():
    graph = build_graph(OfflineLLM())

    out = run(graph, "t2", "send alert for STU001")

    assert out["pending_action"]["name"] == "send_whatsapp_template"

    config = {"configurable": {"thread_id": "t2"}}

    graph.update_state(
        config,
        {"approved": True},
        as_node="agent"
    )

    out = graph.invoke(None, config)

    assert not out.get("pending_action")
    assert "No real WhatsApp message was sent" in out["messages"][-1].content


def test_plain_question_gets_an_answer():
    out = run(
        build_graph(OfflineLLM()),
        "t3",
        "hello"
    )

    assert out["messages"][-1].content

def test_payment_waits_for_human_approval():
    graph = build_graph(OfflineLLM())

    out = run(
        graph,
        "payment-test-1",
        "pay fee for STU001 2000"
    )

    assert out["pending_action"]["name"] == "process_payment"
    assert out["pending_action"]["args"]["amount"] == 2000.0

    config = {
        "configurable": {
            "thread_id": "payment-test-1"
        }
    }

    graph.update_state(
        config,
        {"approved": True},
        as_node="agent"
    )

    out = graph.invoke(None, config)

    assert not out.get("pending_action")
    assert "No real money was transferred" in out["messages"][-1].content

def test_payment_rejected_without_execution():
    graph = build_graph(OfflineLLM())

    out = run(
        graph,
        "payment-reject-1",
        "pay fee for STU001 2000"
    )

    assert out["pending_action"]["name"] == "process_payment"

    config = {
        "configurable": {
            "thread_id": "payment-reject-1"
        }
    }

    graph.update_state(
        config,
        {"pending_action": None},
        as_node="approval"
    )

    out = graph.invoke(None, config)

    assert not out.get("pending_action")
    assert "No real money was transferred" not in out["messages"][-1].content


