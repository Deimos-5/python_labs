from pathlib import Path
import csv
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(STUDENT_FIELDS)

def load_students(path):
    ensure_storage(path)
    students = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV без заголовка")
        if set(reader.fieldnames) != set(STUDENT_FIELDS):
            raise ValueError(f"Неверный набор колонок. Ожидалось: {STUDENT_FIELDS}, получено: {reader.fieldnames}")
        for row in reader:
            if not row: 
                continue
            try:
                student = student_from_dict(row)
                students.append(student)
            except (ValueError, KeyError) as e:
                raise ValueError(f"Ошибка в строке: {e}")
    return students

def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        for student in students:
            writer.writerow(student)

def add_student(path, student):
    validate_student(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)

def list_students(path, sort_by=None):
    students = load_students(path)
    if sort_by is not None:
        if sort_by not in {"fio", "gpa"}:
            raise ValueError(...)
        students = sorted(students, key=lambda x: x[sort_by])
    return students

def find_students(path, substr):
    students = load_students(path)
    substr_lower = substr.lower()
    return [s for s in students if substr_lower in s["fio"].lower()]

def remove_student(path, fio):
    students = load_students(path)
    new_students = [s for s in students if s["fio"] != fio]
    removed_count = len(students) - len(new_students)
    if removed_count > 0:
        save_students(path, new_students)
    return removed_count

def update_student(path, fio, **fields):
    students = load_students(path)
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(...)
    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated_student = student.copy()
            updated_student.update(fields)
            validate_student(updated_student)
            students[i] = updated_student
            save_students(path, students)
            return True
    return False