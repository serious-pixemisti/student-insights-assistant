import random
from pathlib import Path

import pandas as pd
from faker import Faker

SYNTH_PATH = Path("data/synthetic")

FIRST_NAMES = [
    "Emmanuel",
    "Samuel",
    "Isaac",
    "Daniel",
    "Michael",
    "Nana",
    "Joseph",
    "Richard",
    "Eric",
    "Francis",
    "John",
    "George",
    "David",
    "Mohammed",
    "Stephen",
    "Prince",
    "Charles",
    "Kofi",
    "Frank",
    "Benjamin",
]
LAST_NAMES = [
    "Mensah",
    "Owusu",
    "Osei",
    "Boateng",
    "Appiah",
    "Asare",
    "Yeboah",
    "Tetteh",
    "Adjei",
    "Asante",
]
SUBJECTS = ["Maths", "English", "Science", "Social Studies"]

fake = Faker()


def create_students(
    student_count: int = 100,
    first_names: list[str] = FIRST_NAMES,
    last_names: list[str] = LAST_NAMES,
) -> pd.DataFrame:

    first_names = first_names if len(first_names) else FIRST_NAMES
    last_names = last_names if len(last_names) else LAST_NAMES

    students = [
        {
            "student_id": f"S{str(i).zfill(len(str(student_count)))}",
            "name": f"{random.choice(first_names)} {random.choice(last_names)}",
            "grade": random.randint(1, 12),
            "guardian_phone": f"0{random.choice([2, 5])}{random.randint(10000000, 99999999)}",
            "sex": random.choice(["Male", "Female"]),
        }
        for i in range(1, student_count + 1)
    ]

    return pd.DataFrame(students) if students else pd.DataFrame()


def create_scores(
    students: pd.DataFrame, subjects: list[str] = SUBJECTS
) -> pd.DataFrame:
    subjects = subjects if len(subjects) else SUBJECTS

    scores = [
        {
            "student_id": s["student_id"],
            "subject": sub,
            "assessment": "Quiz 1",
            "score": max(0, min(100, int(random.gauss(57.26, 18.2)))),
            "max_score": 100,
            "date": fake.date_between("-60d", "today"),
        }
        for s in students
        for sub in subjects
    ]

    return pd.DataFrame(scores) if scores else pd.DataFrame()


if __name__ == "__main__":
    Path(SYNTH_PATH).mkdir(parents=True, exist_ok=True)

    create_students().to_csv(SYNTH_PATH / "students.csv", index=False)
