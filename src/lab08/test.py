from src.lab08.serialize import students_from_json, students_to_json

print("--- Чтение валидного файла ---")
students = students_from_json("data/lab08/students_input.json")
print(students)

print("\n--- Чтение файла с ошибками (политика skip) ---")
bad_students = students_from_json("data/lab08/students_bad.json")
print(bad_students)

print("\n--- Сохранение в новый файл ---")
students_to_json(students, "data/lab08/students_output.json")
print("Сохранено в data/lab08/students_output.json")