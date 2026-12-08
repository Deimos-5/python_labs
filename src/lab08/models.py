import datetime

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa):
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("fio must be a non-empty string")
    if not isinstance(group, str) or not group.strip():
        raise ValueError("group must be a non-empty string")
    if not isinstance(birthdate, str):
        raise ValueError("birthdate must be a string")
    try:
        b_date = datetime.date.fromisoformat(birthdate)
        if b_date > datetime.date.today():
            raise ValueError("birthdate cannot be in the future")
    except ValueError as e:
        raise ValueError(f"Invalid birthdate: {e}")
    if not isinstance(gpa, (int, float)) or isinstance(gpa, bool):
        raise ValueError("gpa must be a number")
    if not (0 <= gpa <= 5):
        raise ValueError("gpa must be between 0 and 5")

    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa)
    }

def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("Record must be a dictionary")
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError(f"Record must have exactly keys: {STUDENT_FIELDS}")
        
    if not isinstance(rec['fio'], str) or not rec['fio'].strip():
        raise ValueError("fio must be a non-empty string")
    if not isinstance(rec['group'], str) or not rec['group'].strip():
        raise ValueError("group must be a non-empty string")
    if not isinstance(rec['birthdate'], str):
        raise ValueError("birthdate must be a string")
    try:
        b_date = datetime.date.fromisoformat(rec['birthdate'])
        if b_date > datetime.date.today():
            raise ValueError("birthdate cannot be in the future")
    except ValueError as e:
        raise ValueError(f"Invalid birthdate: {e}")
    if not isinstance(rec['gpa'], (int, float)) or isinstance(rec['gpa'], bool):
        raise ValueError("gpa must be a number")
    if not (0 <= rec['gpa'] <= 5):
        raise ValueError("gpa must be between 0 and 5")

def student_age(rec, today=None):
    if today is None:
        today = datetime.date.today()
    b_date = datetime.date.fromisoformat(rec["birthdate"])
    age = today.year - b_date.year
    if (today.month, today.day) < (b_date.month, b_date.day):
        age -= 1
        
    return age

def format_student(rec):
    parts = rec["fio"].strip().split()
    if len(parts) >= 3:
        short_name = f"{parts[0]} {parts[1][0]}.{parts[2][0]}."
    elif len(parts) == 2:
        short_name = f"{parts[0]} {parts[1][0]}."
    else:
        short_name = rec["fio"]
        
    age = student_age(rec)
    
    return f"{short_name} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"

def student_to_dict(rec):
    return rec.copy()

def student_from_dict(d):
    gpa = d["gpa"]
    if isinstance(gpa, str):
        gpa = float(gpa)
    try:
        return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])
    except KeyError as e:
        raise ValueError(f"Missing field in dict: {e}")