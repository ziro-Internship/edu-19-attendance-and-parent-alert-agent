
import json

from app.tools.rag_tools import search_attendance_policy


def test_search_minimum_attendance():
    result = json.loads(
        search_attendance_policy.invoke(
            {"query": "minimum attendance"}
        )
    )

    assert result["status"] == "success"
    assert "75%" in result["results"][0]["content"]


def test_search_critical_attendance():
    result = json.loads(
        search_attendance_policy.invoke(
            {"query": "critical attendance"}
        )
    )

    assert result["status"] == "success"
    assert "65%" in result["results"][0]["content"]


def test_empty_search_query():
    result = json.loads(
        search_attendance_policy.invoke({"query": ""})
    )

    assert result["error"] == "Search query is required"


def test_unrelated_search_query():
    result = json.loads(
        search_attendance_policy.invoke(
            {"query": "football cricket weather"}
        )
    )

    assert result["status"] == "not_found"

