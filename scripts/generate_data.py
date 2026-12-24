
"""Generate synthetic college attendance data.
Never use real student or parent information.
Run: py scripts/generate_data.py --rows 50
"""

import argparse
import json
import random
from pathlib import Path
from faker import Faker

fake = Faker("en_IN")

DEPARTMENTS = ["Computer Science", "Commerce", "Management", "Electronics"]
CITIES = ["Hyderabad", "Warangal", "Vijayawada", "Visakhapatnam", "Karimnagar"]


def make_data(n, seed=42):
    Faker.seed(seed)
    random.seed(seed)

    students = []
    parents = []
    mentors = []
    attendance = []

    for i in range(1, n + 1):
        student_id = f"STU{i:03d}"
        parent_id = f"PAR{i:03d}"
        mentor_id = f"MEN{((i - 1) % 5) + 1:03d}"

        total_classes = random.randint(60, 100)
        attended_classes = random.randint(35, total_classes)

        students.append({
            "student_id": student_id,
            "name": fake.name(),
            "department": random.choice(DEPARTMENTS),
            "year": random.randint(1, 4),
            "parent_id": parent_id,
            "mentor_id": mentor_id,
            "city": random.choice(CITIES)
        })

        parents.append({
            "parent_id": parent_id,
            "name": fake.name(),
            "phone": fake.numerify(text="9#########"),
            "preferred_language": random.choice(["English", "Telugu", "Hindi"])
        })

        attendance.append({
            "attendance_id": f"ATT{i:03d}",
            "student_id": student_id,
            "total_classes": total_classes,
            "attended_classes": attended_classes
        })

    for i in range(1, 6):
        mentors.append({
            "mentor_id": f"MEN{i:03d}",
            "name": fake.name(),
            "department": random.choice(DEPARTMENTS)
        })

    return {
        "students": students,
        "parents": parents,
        "mentors": mentors,
        "attendance": attendance
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=50)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if args.rows < 1:
        parser.error("--rows must be at least 1")

    output_dir = Path(__file__).resolve().parents[1] / "data"
    output_dir.mkdir(exist_ok=True)

    datasets = make_data(args.rows, args.seed)

    for filename, records in datasets.items():
        output = output_dir / f"{filename}.json"
        output.write_text(
            json.dumps(records, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        print(f"Wrote {len(records)} records to {output}")


if __name__ == "__main__":
    main()
