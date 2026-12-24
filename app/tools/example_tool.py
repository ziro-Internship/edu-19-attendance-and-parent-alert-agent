
"""Attendance and Parent Alert Agent tools."""

import json
from pathlib import Path
from math import ceil

from langchain_core.tools import tool

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def _load(filename):
    """Load records from a JSON file."""
    path = DATA_DIR / filename

    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def _find(records, key, value):
    """Find one record using a matching field."""
    return next(
        (
            record for record in records
            if str(record.get(key, "")).lower() == str(value).lower()
        ),
        None
    )


@tool
def fetch_attendance(student_id: str) -> str:
    """Fetch student, parent, mentor and attendance information."""

    students = _load("students.json")
    attendance_records = _load("attendance.json")
    parents = _load("parents.json")
    mentors = _load("mentors.json")

    student = _find(students, "student_id", student_id)

    if not student:
        return json.dumps({"error": "Student not found"})

    attendance = _find(attendance_records, "student_id", student_id)

    if not attendance:
        return json.dumps({"error": "Attendance record not found"})

    parent = _find(parents, "parent_id", student.get("parent_id"))
    mentor = _find(mentors, "mentor_id", student.get("mentor_id"))

    return json.dumps({
        "student": student,
        "attendance": attendance,
        "parent": parent,
        "mentor": mentor
    }, ensure_ascii=False)


@tool
def search_students(query: str) -> str:
    """Search students by student name or student ID."""

    students = _load("students.json")
    search_term = query.strip().lower()

    if not search_term:
        return json.dumps({
            "error": "Search query cannot be empty"
        })

    results = [
        {
            "student_id": student.get("student_id"),
            "name": student.get("name")
        }
        for student in students
        if search_term in str(student.get("name", "")).lower()
        or search_term in str(student.get("student_id", "")).lower()
    ]

    if not results:
        return json.dumps({
            "message": "No matching students found",
            "results": []
        })

    return json.dumps({
        "count": len(results),
        "results": results
    }, ensure_ascii=False)


@tool
def compute_shortfall(total_classes: int, attended_classes: int) -> str:
    """Calculate attendance percentage and extra classes needed for 75%."""

    if total_classes <= 0:
        return json.dumps({
            "error": "Total classes must be greater than zero"
        })

    if attended_classes < 0 or attended_classes > total_classes:
        return json.dumps({
            "error": "Invalid attended classes value"
        })

    percentage = (attended_classes / total_classes) * 100

    classes_needed = max(
        0,
        ceil((0.75 * total_classes - attended_classes) / 0.25)
    )

    if percentage < 65:
        status = "Critical"
    elif percentage < 75:
        status = "Warning"
    else:
        status = "Safe"

    return json.dumps({
        "attendance_percentage": round(percentage, 2),
        "classes_needed": classes_needed,
        "status": status
    })


@tool
def draft_parent_alert(student_id: str) -> str:
    """Draft a parent alert for a student below 75% attendance."""

    students = _load("students.json")
    attendance_records = _load("attendance.json")
    parents = _load("parents.json")

    student = _find(students, "student_id", student_id)

    if not student:
        return json.dumps({"error": "Student not found"})

    attendance = _find(attendance_records, "student_id", student_id)

    if not attendance:
        return json.dumps({"error": "Attendance record not found"})

    parent = _find(parents, "parent_id", student.get("parent_id"))

    if not parent:
        return json.dumps({"error": "Parent record not found"})

    result = json.loads(compute_shortfall.invoke({
        "total_classes": attendance["total_classes"],
        "attended_classes": attendance["attended_classes"]
    }))

    if "error" in result:
        return json.dumps(result)

    if result["status"] == "Safe":
        return json.dumps({
            "message": "No alert required. Attendance is at least 75%."
        })

    message = (
        f"Dear {parent['name']}, your child {student['name']} "
        f"currently has {result['attendance_percentage']}% attendance. "
        f"They need to attend {result['classes_needed']} additional "
        "consecutive classes to reach the 75% requirement."
    )

    return json.dumps({
        "student_id": student_id,
        "parent_id": parent["parent_id"],
        "preferred_language": parent["preferred_language"],
        "attendance_percentage": result["attendance_percentage"],
        "classes_needed": result["classes_needed"],
        "draft_message": message,
        "approval_required": True,
        "sent": False
    }, ensure_ascii=False)


@tool
def send_whatsapp_template(student_id: str, approved: bool) -> str:
    """Simulate WhatsApp delivery only after explicit human approval."""

    if not approved:
        return json.dumps({
            "status": "rejected",
            "message": "Human approval is required.",
            "sent": False
        })

    draft = json.loads(draft_parent_alert.invoke({
        "student_id": student_id
    }))

    if "error" in draft:
        return json.dumps(draft)

    if not draft.get("approval_required"):
        return json.dumps({
            "status": "not_required",
            "message": "No alert is required.",
            "sent": False
        })

    return json.dumps({
        "status": "simulated",
        "message": "Demo notification prepared. No real WhatsApp message was sent.",
        "student_id": student_id,
        "sent": False
    })
