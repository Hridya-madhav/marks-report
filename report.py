import csv
import os
from pathlib import Path


csv_path = Path(__file__).with_name("marks.csv")
with csv_path.open(newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    if not reader.fieldnames or len(reader.fieldnames) < 2:
        raise ValueError("marks.csv must have a Student column and at least one subject column")

    subject_columns = reader.fieldnames[1:]
    students = []
    for row in reader:
        marks = [float(row[subject]) for subject in subject_columns]
        students.append(
            {
                "name": row["Student"],
                "marks": marks,
                "total": sum(marks),
                "average": sum(marks) / len(marks),
            }
        )

if not students:
    raise ValueError("marks.csv must contain at least one student")

overall_average = sum(sum(student["marks"]) for student in students) / (
    len(students) * len(subject_columns)
)
highest_student = max(students, key=lambda student: student["total"])

lines = [
    "## Marks report",
    "",
    f"**Overall average:** {overall_average:.2f}",
    "",
    (
        f"**Highest marks:** {highest_student['name']} "
        f"({highest_student['total']:.2f} total, "
        f"{highest_student['average']:.2f} average)"
    ),
    "",
    "| Student | Average |",
    "| --- | ---: |",
]
lines.extend(
    f"| {student['name']} | {student['average']:.2f} |" for student in students
)

report = "\n".join(lines)
print(report)

summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
if summary_path:
    with open(summary_path, "a", encoding="utf-8") as summary_file:
        summary_file.write(report + "\n")
