import json
from src.lab08.models import student_to_dict, student_from_dict

def students_to_json(students, path):
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path):
    with open(path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    valid_students = []
    for i, item in enumerate(raw_data):
        try:
            valid_students.append(student_from_dict(item))
        except ValueError as e:
            print(f"Пропущена запись {i}: {e}")
            
    return valid_students