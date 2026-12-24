
"""Day 10 RAG tool for attendance policy document search."""

import json
import re
from pathlib import Path

from langchain_core.tools import tool


POLICY_FILE = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "attendance_policy.txt"
)


@tool
def search_attendance_policy(query: str) -> str:
    """Search the college attendance policy for relevant information."""

    if not query.strip():
        return json.dumps({"error": "Search query is required"})

    if not POLICY_FILE.exists():
        return json.dumps({"error": "Attendance policy document not found"})

    content = POLICY_FILE.read_text(encoding="utf-8")

    sections = re.split(r"\n(?=\d+\.)", content.strip())

    stop_words = {
        "what", "is", "the", "a", "an", "for",
        "to", "of", "in", "and", "are", "how",
        "can", "do", "does", "me", "tell"
    }

    query_words = {
        word.lower()
        for word in re.findall(r"[a-zA-Z0-9]+", query)
        if word.lower() not in stop_words
    }

    results = []

    for section in sections:
        section_words = {
            word.lower()
            for word in re.findall(r"[a-zA-Z0-9]+", section)
        }

        score = len(query_words & section_words)

        if score > 0:
            results.append({
                "score": score,
                "content": section.strip()
            })

    results.sort(key=lambda item: item["score"], reverse=True)

    if not results:
        return json.dumps({
            "status": "not_found",
            "message": "No relevant attendance policy information found."
        })

    return json.dumps({
        "status": "success",
        "query": query,
        "results": results[:3]
    })
