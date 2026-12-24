from app.graph import build_graph


def test_graph_has_required_nodes():
    graph = build_graph()
    graph_nodes = graph.get_graph().nodes

    assert "agent" in graph_nodes
    assert "approval" in graph_nodes
    assert "tools" in graph_nodes


def test_graph_has_start_and_end():
    graph = build_graph()
    graph_nodes = graph.get_graph().nodes

    assert "__start__" in graph_nodes
    assert "__end__" in graph_nodes


def test_graph_can_be_compiled():
    graph = build_graph()

    assert graph is not None
    assert hasattr(graph, "invoke")