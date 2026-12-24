from langchain_core.messages import HumanMessage

from app.graph import build_graph
from app.llm import OfflineLLM


def test_conversation_memory_keeps_previous_messages():
    graph = build_graph(OfflineLLM())

    config = {
        "configurable": {
            "thread_id": "day10-memory-test"
        }
    }

    # First conversation
    graph.invoke(
        {
            "messages": [
                HumanMessage(content="My student ID is STU001")
            ]
        },
        config
    )

    # Second conversation using the same thread
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content="What is my student ID?")
            ]
        },
        config
    )

    user_messages = [
        message.content
        for message in result["messages"]
        if isinstance(message, HumanMessage)
    ]

    assert "My student ID is STU001" in user_messages
    assert "What is my student ID?" in user_messages