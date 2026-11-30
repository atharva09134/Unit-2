"""
Student Record and Academic Management System - Version 2
Unit 2: Data Organization using Python Collections

How each data structure is used
  String      : names, departments, e-mail IDs, addresses
  List        : the list of student records, subjects, marks, attendance
  Tuple       : immutable identity  (roll number, registration number, date of birth)
  Set         : valid departments, subjects, clubs, used roll numbers (fast duplicate check)
  Dictionary  : the complete student profile, plus grouping/counting in reports

Run:  python student_record_v2.py
"""

# ---------------------------------------------------------------
# SETS - master data (unique values only)
# ---------------------------------------------------------------
DEPARTMENTS = {"CSE", "ECE", "MECH", "CIVIL"}
SUBJECT_POOL = {"Mathematics", "Physics", "Programming", "English", "Data Structures"}
CLUB_POOL = {"Coding", "Robotics", "Music", "Sports", "Drama"}

# ---------------------------------------------------------------
# LIST of dictionaries - all student records live here
# ---------------------------------------------------------------
students = []
used_roll_numbers = set()   # SET: O(1) duplicate detection
used_reg_numbers = set()


# ================================================================
# Input helpers (with validation)
# ================================================================
def ask_text(prompt, allow_empty=False):
    """Ask for text; strip and collapse extra spaces; re-ask if empty."""
    while True:
        value = " ".join(input(prompt).split())
        if value != "" or allow_empty:
            return value
        print("  This field cannot be empty.")


def ask_int(prompt, low, high):
    """Ask for a whole number between low and high (inclusive)."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and low <= int(text) <= high:
            return int(text)
        print(f"  Please enter a whole number between {low} and {high}.")


def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (yes/no): ").strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("  Please type 'yes' or 'no'.")


def ask_from_set(prompt, valid_set):
    """Ask for one value that must belong to valid_set (case-insensitive)."""
    lookup = {item.lower(): item for item in valid_set}  # dict comprehension
    while True:
        value = input(f"{prompt} {sorted(valid_set)}: ").strip().lower()
        if value in lookup:
            return lookup[value]
        print("  Not a valid option. Choose from the list shown.")


def ask_many_from_set(prompt, valid_set, minimum=0):
    """Ask for comma-separated values, all from valid_set. Returns a list (no repeats)."""
    lookup = {item.lower(): item for item in valid_set}
    while True:
        raw = input(f"{prompt} {sorted(valid_set)}\n  (comma separated): ")
        picked = [p.strip().lower() for p in raw.split(",") if p.strip() != ""]
        if all(p in lookup for p in picked) and len(picked) >= minimum:
            return list(dict.fromkeys(lookup[p] for p in picked))  # remove repeats, keep order
        print(f"  Choose at least {minimum} valid option(s) from the list.")


def ask_email():
    while True:
        email = ask_text("E-mail ID: ").lower()
        local, _, domain = email.partition("@")
        if local != "" and "." in domain and email.count("@") == 1 and " " not in email:
            return email
        print("  Enter a valid e-mail such as name@example.com")


def ask_phone():
    while True:
        phone = ask_text("Phone (10 digits): ")
        if phone.isdigit() and len(phone) == 10:
            return phone
        print("  Phone number must be exactly 10 digits.")


def ask_dob():
    """Ask for date of birth as YYYY-MM-DD and return a tuple (year, month, day)."""
    while True:
        parts = input("Date of birth (YYYY-MM-DD): ").strip().split("-")
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            year, month, day = (int(p) for p in parts)
            if 1990 <= year <= 2015 and 1 <= month <= 12 and 1 <= day <= 31:
                return (year, month, day)
        print("  Enter a valid date, e.g. 2005-08-21")


# ================================================================
# Core helper functions
# ================================================================
def average(numbers):
    """Average of a list of numbers; 0 for an empty list (empty-record safe)."""
    return round(sum(numbers) / len(numbers), 2) if len(numbers) > 0 else 0


def grade_for(avg):
    if avg >= 90:
        return "A+"
    if avg >= 80:
        return "A"
    if avg >= 70:
        return "B"
    if avg >= 60:
        return "C"
    if avg >= 50:
        return "D"
    return "F"


def find_student(roll_number):
    """Linear search through the list of records. Returns the profile dict or None."""
    roll_number = roll_number.strip().upper()
    for student in students:
        if student["identity"][0] == roll_number:
            return student
    return None


def build_student(roll, reg, dob, name, department, subjects, marks, attendance, clubs, email, phone, address):
    """Create a student profile dictionary and register its unique IDs."""
    profile = {
        "identity": (roll, reg, dob),      # TUPLE - cannot be changed after creation
        "roll_number": roll,
        "name": name,
        "department": department,
        "subjects": subjects,              # LIST of subject names
        "marks": marks,                    # LIST of marks aligned with subjects
        "attendance": attendance,          # LIST of attendance % aligned with subjects
        "clubs": set(clubs),               # SET of club names
        "contact": {"email": email, "phone": phone, "address": address},  # nested DICT
    }
    students.append(profile)
    used_roll_numbers.add(roll)
    used_reg_numbers.add(reg)
    return profile


def print_profile(student):
    roll, reg, (y, m, d) = student["identity"]   # tuple unpacking (nested)
    avg = average(student["marks"])
    print("\n  " + "-" * 52)
    print(f"  Roll Number   : {roll}")
    print(f"  Registration  : {reg}")
    print(f"  Date of Birth : {d:02d}-{m:02d}-{y}")
    print(f"  Name          : {student['name']}")
    print(f"  Department    : {student['department']}")
    print("  Subject-wise  :")
    for subject, mark, att in zip(student["subjects"], student["marks"], student["attendance"]):
        print(f"      {subject:<16} Marks: {mark:>3}   Attendance: {att:>3}%")
    print(f"  Average / Grade: {avg} / {grade_for(avg)}")
    print(f"  Clubs         : {', '.join(sorted(student['clubs'])) or 'None'}")
    contact = student["contact"]
    print(f"  Contact       : {contact['email']} | {contact['phone']} | {contact['address']}")
    print("  " + "-" * 52)


# ================================================================
# Operations
# ================================================================
def add_student():
    print("\n--- Add Student ---")
    while True:
        roll = ask_text("Roll number: ").upper()
        if roll in used_roll_numbers:
            print("  Duplicate! That roll number already exists.")
        else:
            break
    while True:
        reg = ask_text("Registration number: ").upper()
        if reg in used_reg_numbers:
            print("  Duplicate! That registration number already exists.")
        else:
            break
    dob = ask_dob()
    name = ask_text("Name: ").title()
    department = ask_from_set("Department", DEPARTMENTS)
    subjects = ask_many_from_set("Subjects", SUBJECT_POOL, minimum=1)
    marks = [ask_int(f"Marks in {s} (0-100): ", 0, 100) for s in subjects]
    attendance = [ask_int(f"Attendance in {s} (0-100): ", 0, 100) for s in subjects]
    clubs = ask_many_from_set("Clubs (optional)", CLUB_POOL, minimum=0)
    email = ask_email()
    phone = ask_phone()
    address = ask_text("Address: ")

    profile = build_student(roll, reg, dob, name, department, subjects, marks,
                            attendance, clubs, email, phone, address)
    print(f"\nStudent {profile['name']} added successfully.")


def search_student():
    print("\n--- Search Student ---")
    roll = ask_text("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        print(f"  No student found with roll number {roll.upper()}.")
    else:
        print_profile(student)


def update_student():
    print("\n--- Update Student ---")
    student = find_student(ask_text("Enter roll number to update: "))
    if student is None:
        print("  Student not found.")
        return
    print(f"Updating {student['name']}")
    print("  1. Name\n  2. Department\n  3. Marks of a subject\n  4. Attendance of a subject")
    print("  5. Clubs\n  6. Contact information")
    choice = ask_int("What do you want to update? (1-6): ", 1, 6)

    if choice == 1:
        student["name"] = ask_text("New name: ").title()
    elif choice == 2:
        student["department"] = ask_from_set("New department", DEPARTMENTS)
    elif choice in (3, 4):
        subject = ask_from_set("Subject", set(student["subjects"]))
        position = student["subjects"].index(subject)   # list method
        if choice == 3:
            student["marks"][position] = ask_int("New marks (0-100): ", 0, 100)
        else:
            student["attendance"][position] = ask_int("New attendance (0-100): ", 0, 100)
    elif choice == 5:
        student["clubs"] = set(ask_many_from_set("New clubs", CLUB_POOL))
    else:
        student["contact"]["email"] = ask_email()
        student["contact"]["phone"] = ask_phone()
        student["contact"]["address"] = ask_text("Address: ")
    print("Record updated successfully.")


def delete_student():
    print("\n--- Delete Student ---")
    student = find_student(ask_text("Enter roll number to delete: "))
    if student is None:
        print("  Student not found.")
        return
    if ask_yes_no(f"Delete {student['name']}?"):
        students.remove(student)
        used_roll_numbers.discard(student["identity"][0])
        used_reg_numbers.discard(student["identity"][1])
        print("Record deleted.")
    else:
        print("Deletion cancelled.")


def display_students():
    print("\n--- All Students ---")
    if not students:
        print("No records available.")
        return
    print(f"{'Roll':<9}{'Name':<18}{'Dept':<7}{'Average':<9}{'Grade':<7}{'Avg Att%':<9}")
    print("-" * 59)
    for student in sorted(students, key=lambda s: s["identity"][0]):
        avg = average(student["marks"])
        print(f"{student['identity'][0]:<9}{student['name']:<18}{student['department']:<7}"
              f"{avg:<9}{grade_for(avg):<7}{average(student['attendance']):<9}")


def class_statistics():
    print("\n--- Class Average and Highest Scorer ---")
    if not students:
        print("No records available.")
        return
    averages = {s["name"]: average(s["marks"]) for s in students}     # dict comprehension
    class_avg = average(list(averages.values()))
    top_score = max(averages.values())
    toppers = [name for name, avg in averages.items() if avg == top_score]
    print(f"Class average   : {class_avg}")
    print(f"Highest scorer  : {', '.join(toppers)} ({top_score})")
    print(f"Lowest average  : {min(averages, key=averages.get)} ({min(averages.values())})")

    # subject-wise averages using a dict of lists
    marks_by_subject = {}
    for student in students:
        for subject, mark in zip(student["subjects"], student["marks"]):
            marks_by_subject.setdefault(subject, []).append(mark)
    print("\nSubject-wise average:")
    for subject, marks in sorted(marks_by_subject.items()):
        print(f"  {subject:<16}: {average(marks):>6}   ({len(marks)} students)")


def list_by_department():
    print("\n--- Students by Department ---")
    if not students:
        print("No records available.")
        return
    groups = {}
    for student in students:
        groups.setdefault(student["department"], []).append(student["name"])
    for department in sorted(groups):
        print(f"  {department:<6}: {', '.join(sorted(groups[department]))}")


def count_students():
    print("\n--- Student Count ---")
    print(f"Total students: {len(students)}")
    counts = {}
    for student in students:
        counts[student["department"]] = counts.get(student["department"], 0) + 1
    for department, count in sorted(counts.items()):
        print(f"  {department:<6}: {count}")
    empty_departments = DEPARTMENTS.difference(counts)   # set difference
    if empty_departments:
        print(f"  Departments with no students: {sorted(empty_departments)}")


def generate_reports():
    print("\n--- Reports ---")
    if not students:
        print("No records available.")
        return
    # Club membership using sets
    members = {}
    for student in students:
        for club in student["clubs"]:
            members.setdefault(club, set()).add(student["name"])
    print("Club membership:")
    for club in sorted(members):
        print(f"  {club:<9}: {', '.join(sorted(members[club]))}")
    all_members = set().union(*members.values()) if members else set()
    no_club = {s["name"] for s in students}.difference(all_members)
    print(f"  Not in any club: {sorted(no_club) or 'None'}")
    print(f"  Clubs with no members: {sorted(CLUB_POOL.difference(members)) or 'None'}")

    # Low attendance warning
    print("\nStudents needing attention (avg attendance < 75% or average < 50):")
    flagged = [s["name"] for s in students
               if average(s["attendance"]) < 75 or average(s["marks"]) < 50]
    print(f"  {', '.join(flagged) if flagged else 'None'}")


def load_sample_data():
    """Add demo students so the other menu options can be tried quickly."""
    samples = [
        ("CS101", "REG001", (2005, 8, 21), "Asha Rao", "CSE", ["Mathematics", "Programming", "Data Structures"],
         [92, 95, 90], [90, 94, 92], ["Coding", "Music"], "asha@example.com", "9876543210", "Pune"),
        ("CS102", "REG002", (2004, 11, 2), "Rahul Verma", "CSE", ["Mathematics", "Programming", "English"],
         [58, 49, 66], [70, 65, 72], ["Sports"], "rahul@example.com", "9876500011", "Mumbai"),
        ("EC201", "REG003", (2005, 3, 14), "Meera Iyer", "ECE", ["Mathematics", "Physics", "English"],
         [81, 77, 85], [88, 91, 85], ["Robotics", "Coding"], "meera@example.com", "9812345678", "Chennai"),
        ("ME301", "REG004", (2004, 1, 30), "Karan Singh", "MECH", ["Physics", "Mathematics"],
         [45, 38], [60, 55], [], "karan@example.com", "9900112233", "Delhi"),
    ]
    added = 0
    for sample in samples:
        if sample[0] not in used_roll_numbers:     # skip if already loaded
            build_student(*sample)
            added += 1
    print(f"Sample data loaded: {added} student(s) added.")


# ================================================================
# Menu
# ================================================================
def main():
    print("=" * 60)
    print("  STUDENT RECORD & ACADEMIC MANAGEMENT SYSTEM  (v2.0)")
    print("      Data Organization using Python Collections")
    print("=" * 60)
    menu = {
        "1": ("Add student", add_student),
        "2": ("Search student by roll number", search_student),
        "3": ("Update student", update_student),
        "4": ("Delete student", delete_student),
        "5": ("Display all students", display_students),
        "6": ("Class average & highest scorer", class_statistics),
        "7": ("List students by department", list_by_department),
        "8": ("Count students", count_students),
        "9": ("Reports (clubs / attention list)", generate_reports),
        "10": ("Load sample data", load_sample_data),
        "0": ("Exit", None),
    }
    while True:
        print("\n============ MAIN MENU ============")
        for key, (label, _) in menu.items():
            print(f"{key:>2}. {label}")
        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in menu:
            menu[choice][1]()
        else:
            print("Invalid choice. Please select a number from the menu.")


if __name__ == "__main__":
    main()
