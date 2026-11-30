# Unit 2 – Data Organization using Python Collections

**Project:** Student Record and Academic Management System – Version 2
**Source code:** [`../student_record_v2.py`](../student_record_v2.py) · **Mini-project:** [`../mini_project/data_wrangler.py`](../mini_project/data_wrangler.py)

---

## 1. Problem Analysis

Version 1 stored every student in one flat list and could not update or delete records, search quickly, group by department or hold richer information (clubs, contact details, identity numbers). Version 2 must **store, organise, update and retrieve** complete student profiles using Python’s built-in collections.

| Item | Details |
|------|---------|
| Information stored | Roll number, registration number, date of birth, name, department, subjects, marks, attendance, clubs, e-mail, phone, address |
| Inputs | Typed by the user through a numbered menu |
| Outputs | Tables, individual profiles, class statistics, department lists, counts, club reports |
| Relationships | One student → many subjects (each with marks and attendance) → belongs to one department → can join many clubs |

## 2. Data Structure Selection Report

| Data | Structure | Why this structure? |
|------|-----------|---------------------|
| Names, departments, e-mail, address | **String** | Text; cleaned with `.strip()`, `.title()`, `.lower()`, `.split()` |
| All student records | **List of dictionaries** | Ordered, grows/shrinks, easy to loop and sort |
| Subjects of a student | **List** | Ordered; position links a subject to its marks and attendance |
| Marks, attendance | **List** (aligned with subjects) | `sum()`, `len()`, `zip()` work directly |
| Identity `(roll, registration no., (y, m, d))` | **Tuple** | Must never change after enrolment; tuples are immutable and unpackable |
| Valid departments, subject pool, club pool | **Set** | Unique values, fast membership test, set maths (`difference`) |
| Used roll / registration numbers | **Set** | O(1) duplicate detection |
| Student’s clubs | **Set** | A club cannot be listed twice; `union` / `difference` give reports |
| Complete student profile | **Dictionary** | Named fields (`name`, `marks`, `contact`) are clearer than positions |
| Contact information | **Nested dictionary** | Groups e-mail / phone / address inside the profile |
| Counting / grouping (per department, per subject) | **Dictionary** | `counts[dept] += 1`, `groups.setdefault(dept, [])` |

### Profile layout
```python
{
  "identity": ("CS101", "REG001", (2005, 8, 21)),   # tuple
  "roll_number": "CS101",
  "name": "Asha Rao",                                # string
  "department": "CSE",
  "subjects": ["Mathematics", "Programming"],        # list
  "marks": [92, 95],                                 # list
  "attendance": [90, 94],                            # list
  "clubs": {"Coding", "Music"},                      # set
  "contact": {"email": "asha@example.com", "phone": "9876543210", "address": "Pune"}  # dict
}
```

## 3. Algorithms
* **Add** – read roll no. (reject if in `used_roll_numbers`), registration no., DOB (tuple), name, department (must be in `DEPARTMENTS`), subjects (⊆ `SUBJECT_POOL`), marks and attendance per subject, clubs, contact → build dictionary → append to list → register IDs in the sets.
* **Search** – read roll no.; scan the list; compare `student["identity"][0]`; return the profile or `None`.
* **Update** – find student; ask which field; validate new value; overwrite it (the identity tuple cannot be changed).
* **Delete** – find student; confirm (yes/no); `list.remove()`; `set.discard()` both IDs.
* **Average / highest scorer** – dictionary `name → average`; `max()` of values; collect everyone equal to the maximum (handles ties).
* **List by department** – loop once, `groups.setdefault(dept, []).append(name)`.
* **Count** – loop once, `counts[dept] = counts.get(dept, 0) + 1`; `DEPARTMENTS.difference(counts)` shows empty departments.
* **Reports** – club → set of members; students in no club = all names − union of members; attention list = low attendance or low average.

## 4. Flowcharts

### 4.1 Add student
```mermaid
flowchart TD
    A([Start]) --> B[/"Read roll number"/]
    B --> C{"In used_roll_numbers?"}
    C -- Yes --> B
    C -- No --> D[/"Read registration no, DOB, name"/]
    D --> E[/"Department must be in DEPARTMENTS"/]
    E --> F[/"Subjects, then marks and attendance per subject"/]
    F --> G[/"Clubs, e-mail, phone, address"/]
    G --> H["Build profile dictionary"]
    H --> I["Append to students list, add IDs to sets"]
    I --> J([End])
```

### 4.2 Search student
```mermaid
flowchart TD
    A([Start]) --> B[/"Read roll number"/]
    B --> C["Clean to upper case"]
    C --> D{"Next student in list?"}
    D -- Yes --> E{"identity[0] equals roll?"}
    E -- Yes --> F["Return profile"] --> Z([End])
    E -- No --> D
    D -- No --> G["Return None: not found"] --> Z
```

### 4.3 Update record
```mermaid
flowchart TD
    A([Start]) --> B[/"Read roll number"/]
    B --> C{"Student found?"}
    C -- No --> X["Print not found"] --> Z([End])
    C -- Yes --> D[/"Choose field 1-6"/]
    D --> E[/"Read and validate new value"/]
    E --> F["Overwrite value in dictionary"]
    F --> G["Print updated"] --> Z
```

### 4.4 Delete record
```mermaid
flowchart TD
    A([Start]) --> B[/"Read roll number"/]
    B --> C{"Student found?"}
    C -- No --> X["Print not found"] --> Z([End])
    C -- Yes --> D{"Confirm yes?"}
    D -- No --> Y["Print cancelled"] --> Z
    D -- Yes --> E["Remove from list"]
    E --> F["Discard IDs from sets"]
    F --> G["Print deleted"] --> Z
```

### 4.5 Display records
```mermaid
flowchart TD
    A([Start]) --> B{"List empty?"}
    B -- Yes --> C["Print no records"] --> Z([End])
    B -- No --> D["Print header"]
    D --> E["Sort by roll number"]
    E --> F{"More students?"}
    F -- Yes --> G["Print row: roll, name, dept, average, grade"] --> F
    F -- No --> Z
```

### 4.6 Calculate average
```mermaid
flowchart TD
    A([Start]) --> B{"List empty?"}
    B -- Yes --> C["Print no records"] --> Z([End])
    B -- No --> D["averages = name to average dictionary"]
    D --> E["class average = mean of values"]
    E --> F["top = max of values"]
    F --> G["toppers = names equal to top"]
    G --> H["Group marks by subject, print subject averages"] --> Z
```

### 4.7 Generate reports
```mermaid
flowchart TD
    A([Start]) --> B["members = club to set of names"]
    B --> C["Print each club and members"]
    C --> D["no_club = all names minus union of members"]
    D --> E["empty clubs = CLUB_POOL minus members keys"]
    E --> F["flagged = attendance below 75 or average below 50"]
    F --> G["Print lists"] --> Z([End])
```

## 5. Pseudocode
```text
AddStudent
  REPEAT READ roll UNTIL roll NOT IN used_roll_numbers
  REPEAT READ reg  UNTIL reg  NOT IN used_reg_numbers
  dob ← (year, month, day)                       // tuple
  READ name, department (∈ DEPARTMENTS)
  subjects ← list chosen from SUBJECT_POOL
  FOR EACH subject: READ mark, READ attendance → append to lists
  clubs ← set chosen from CLUB_POOL
  profile ← {identity:(roll,reg,dob), name, department, subjects, marks, attendance, clubs, contact:{...}}
  APPEND profile TO students ; ADD roll, reg TO the sets

FindStudent(roll)
  FOR EACH s IN students: IF s.identity[0] = roll THEN RETURN s
  RETURN None

UpdateStudent
  s ← FindStudent(READ roll) ; IF s = None THEN DISPLAY "not found" ; RETURN
  READ choice ; CASE choice OF name | department | subject mark | subject attendance | clubs | contact
  validate new value ; s[field] ← value

DeleteStudent
  s ← FindStudent(READ roll) ; IF s = None THEN RETURN
  IF confirm THEN REMOVE s FROM students ; DISCARD s.roll, s.reg FROM sets

ClassStatistics
  averages ← { s.name : AVERAGE(s.marks) FOR s IN students }
  DISPLAY MEAN(averages.values), MAX(averages.values), names with that maximum
  FOR EACH (subject, mark) IN ALL students: marks_by_subject[subject].append(mark)
  DISPLAY AVERAGE per subject

CountStudents
  FOR EACH s: counts[s.department] ← counts.get(s.department, 0) + 1
  DISPLAY counts ; DISPLAY DEPARTMENTS − counts.keys
```

## 6. Testing

| # | Type | Test | Expected | Result |
|---|------|------|----------|--------|
| 1 | Manual | Load sample data (10) then display (5) | 4 students listed, sorted by roll | Pass |
| 2 | Dry run | CS101 marks 92, 95, 90 | average (92+95+90)/3 = 92.33 → A+ | Pass |
| 3 | Duplicate | Add roll `cs101` twice | “Duplicate! That roll number already exists.” | Pass |
| 4 | Duplicate | Reuse a registration number | Rejected | Pass |
| 5 | Invalid | DOB `2005-13-01` | “Enter a valid date” | Pass |
| 6 | Invalid | Department `IT` (not in set) | “Not a valid option” | Pass |
| 7 | Invalid | Subject `math,programming` (typo) | Re-asked; only valid subjects accepted | Pass |
| 8 | Boundary | Marks `0`, `100` accepted; `101`, `-1`, `abc` rejected | As stated | Pass |
| 9 | Invalid | Phone `12345` | “must be exactly 10 digits” | Pass |
| 10 | Empty | Display / average / reports with no students | “No records available.” | Pass |
| 11 | Empty | Search unknown roll `zz9` | “No student found” | Pass |
| 12 | Logic | Update marks of CS999 to 99 | Average recalculated on next display | Pass |
| 13 | Logic | Delete with “no” | “Deletion cancelled”, record kept | Pass |
| 14 | Logic | Delete with “yes” | Record removed, roll number reusable | Pass |
| 15 | Logic | Menu choice `11` | “Invalid choice” | Pass |

A recorded session is in [`sample_output_student_record_v2.txt`](sample_output_student_record_v2.txt); the Data Wrangler output is in [`sample_output_data_wrangler.txt`](sample_output_data_wrangler.txt).

## 7. Observations
* A **set** of used roll numbers makes the duplicate check instant, whereas scanning the list would grow slower with more students.
* Keeping marks and attendance in lists *aligned with subjects* is simple but fragile: if one list were edited without the others the data would be inconsistent. Unit 4 solves this with objects, and Unit 3/5 with dictionaries/DataFrames.
* A **tuple** for the identity prevents accidental changes to roll number, registration number and date of birth.

## 8. Mini-project: “Data Wrangler” – requirement mapping
| Requirement | Where in `data_wrangler.py` |
|-------------|-----------------------------|
| Multi-line messy string | `RAW_DATA` |
| `.split()`, `.strip()`, `.lower()`, `.title()` | Section 1 |
| List of cleaned names | `names` |
| List comprehension for valid e-mails | `names_with_email = [...]` |
| ≥ 2 list methods | `.append()`, `.sort()`, `.remove()` (plus `.index()`, `.count()`) |
| Tuple config + unpacking + `.count()/.index()` | `CONFIG`, `max_users, default_role, ... = CONFIG` |
| Set of domains + banned domains + set operations | Section 4: `intersection`, `difference`, `union` |
| Name → age dictionary + dict comprehension | `age_map`, `over_threshold` |
| `.items()` formatted summary | “FINAL SUMMARY” table |

## 9. Screenshots
Add terminal screenshots to [`../screenshots/`](../screenshots/).
