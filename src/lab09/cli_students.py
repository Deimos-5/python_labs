import argparse
import sys
from pathlib import Path

from src.lab09.group import (
    add_student, list_students, find_students,
    remove_student, update_student, ensure_storage
)
from src.lab08.models import format_student, make_student


def main():
    parser = argparse.ArgumentParser(description="CLI для управления базой студентов (CRUD на CSV)")
    parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к файлу базы данных (по умолчанию: data/lab09/students.csv)")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Доступные команды")

    parser_add = subparsers.add_parser("add", help="Добавить студента")
    parser_add.add_argument("--fio", required=True, help="ФИО студента")
    parser_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    parser_add.add_argument("--group", required=True, help="Номер группы")
    parser_add.add_argument("--gpa", required=True, type=float, help="Средний балл (0-5)")

    parser_list = subparsers.add_parser("list", help="Вывести список студентов")
    parser_list.add_argument("--sort", choices=["fio", "gpa"], default=None, help="Поле для сортировки (fio или gpa)")

    parser_find = subparsers.add_parser("find", help="Найти студента по подстроке в ФИО")
    parser_find.add_argument("--fin", required=True, help="Подстрока для поиска")

    parser_remove = subparsers.add_parser("remove", help="Удалить студента по ФИО")
    parser_remove.add_argument("--fio", required=True, help="ФИО для удаления")

    parser_update = subparsers.add_parser("update", help="Обновить данные студента")
    parser_update.add_argument("--fio", required=True, help="ФИО студента для обновления")
    parser_update.add_argument("--birthdate", help="Новая дата рождения (YYYY-MM-DD)")
    parser_update.add_argument("--group", help="Новая группа")
    parser_update.add_argument("--gpa", type=float, help="Новый средний балл (0-5)")

    args = parser.parse_args()

    try:
        ensure_storage(args.db)

        if args.command == "add":
            student = make_student(
                fio=args.fio,
                birthdate=args.birthdate,
                group=args.group,
                gpa=args.gpa
            )
            add_student(args.db, student)
            print(f"Добавлен студент: {student['fio']}")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Список студентов пуст.")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.fin)
            if not students:
                print(f"Студенты с подстрокой '{args.fin}' не найдены.")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {}
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if not fields:
                print("Ошибка: не указано ни одного поля для обновления.", file=sys.stderr)
                sys.exit(1)

            success = update_student(args.db, args.fio, **fields)
            if success:
                print(f"Студент {args.fio} обновлен.")
            else:
                print(f"Студент {args.fio} не найден.", file=sys.stderr)
                sys.exit(1)

    except (ValueError, KeyError, FileNotFoundError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()