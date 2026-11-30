"""
The "Data Wrangler" Analytics Tool
Mini-Project: Data Structures (Unit 2)

Parses a messy, scraped block of user data, cleans it, removes duplicates,
groups the information and prints a structured report.

Concepts: Strings, Lists (+ comprehensions), Tuples, Sets, Dictionaries (+ comprehensions)

Run:  python data_wrangler.py
"""

# ================================================================
# RAW DATA: messy text "scraped" from an old database
# Format of each line:  name , email , age
# ================================================================
RAW_DATA = """
   Alice  Johnson , alice@gmail.com , 24
bob smith, BOB@Email.com , 31
CHARLIE brown, charlie@email.com, 24
David Lee , , 30
  eve   adams, eve@spam-mail.com, 27
FRANK white,frank@tempmail.org ,  19
alice johnson , ALICE@gmail.com, 24
Grace Hopper, grace@navy.mil, 45
hank miller, hank@@email.com, 33
ivy chen, ivy@gmail.com, abc
 jack  ryan , jack@email.com , 26

"""

# ================================================================
# TUPLE: immutable system configuration (Section 3 uses it)
# (max_users, default_role, version, age_threshold)
# ================================================================
CONFIG = (100, "Guest", "v1.2", 25)


def is_valid_email(email):
    """A very simple email check: one '@', no spaces, and a dot in the domain."""
    if email.count("@") != 1 or " " in email:
        return False
    local_part, domain = email.split("@")
    return local_part != "" and "." in domain and not domain.startswith(".")


def print_section(title):
    """Print a clearly labeled section header."""
    print("\n" + "=" * 64)
    print(f"  {title}")
    print("=" * 64)


def main():
    # ============================================================
    # SECTION 1: STRINGS - clean the messy text
    # ============================================================
    print_section("SECTION 1: STRING CLEANING")

    lines = RAW_DATA.strip().split("\n")  # split the block into lines
    print(f"Raw lines found: {len(lines)}")

    cleaned_rows = []  # list of (name, email, age) tuples
    for line in lines:
        line = line.strip()
        if line == "":
            continue  # skip blank lines
        parts = [part.strip() for part in line.split(",")]  # split & strip each field
        if len(parts) != 3:
            print(f"  Skipped malformed line: {line!r}")
            continue

        name = " ".join(parts[0].split()).title()  # collapse extra spaces, Title Case
        email = parts[1].lower()                    # emails are case-insensitive
        age = int(parts[2]) if parts[2].isdigit() else None  # invalid age -> None

        if email != "" and not is_valid_email(email):
            print(f"  Invalid email for {name}: {email!r} (ignored)")
            email = ""
        if age is None:
            print(f"  Invalid age for {name}: {parts[2]!r} (ignored)")

        cleaned_rows.append((name, email, age))  # tuple: one cleaned record

    print("\nCleaned records (name, email, age):")
    for row in cleaned_rows:
        print(f"  {row}")

    # Remove duplicate users: same name + email => the same person
    seen = set()
    unique_rows = []
    for row in cleaned_rows:
        key = (row[0], row[1])
        if key not in seen:
            seen.add(key)
            unique_rows.append(row)
    removed = len(cleaned_rows) - len(unique_rows)
    print(f"\nDuplicates removed: {removed}  ->  {len(unique_rows)} unique users remain")

    # ============================================================
    # SECTION 2: LISTS and list comprehensions
    # ============================================================
    print_section("SECTION 2: LIST PROCESSING")

    names = [row[0] for row in unique_rows]  # list of cleaned names
    print(f"All names           : {names}")

    # List comprehension: only users who provided a VALID email
    names_with_email = [name for name, email, age in unique_rows if email != ""]
    print(f"Names with an email : {names_with_email}")

    # Built-in list methods
    names.append("Zara Khan")      # .append() adds to the end
    print(f"After append()      : {names[-3:]} ...")
    names.sort()                   # .sort() orders alphabetically
    print(f"After sort()        : {names}")
    names.remove("Zara Khan")      # .remove() deletes the first matching item
    print(f"After remove()      : {names}")
    print(f"Index of 'Grace Hopper': {names.index('Grace Hopper')}  |  "
          f"Count of 'Bob Smith': {names.count('Bob Smith')}")

    # ============================================================
    # SECTION 3: TUPLES - configuration + unpacking
    # ============================================================
    print_section("SECTION 3: TUPLES (CONFIGURATION)")

    max_users, default_role, version, age_threshold = CONFIG  # tuple unpacking
    print(f"CONFIG            : {CONFIG}")
    print(f"max_users         : {max_users}")
    print(f"default_role      : {default_role}")
    print(f"version           : {version}")
    print(f"age_threshold     : {age_threshold}")
    print(f"CONFIG.index('v1.2')   -> position {CONFIG.index('v1.2')}")
    print(f"CONFIG.count('Guest')  -> {CONFIG.count('Guest')} time(s)")
    print(f"Capacity check    : {len(unique_rows)} users of {max_users} allowed")

    # ============================================================
    # SECTION 4: SETS - unique domains and banned domains
    # ============================================================
    print_section("SECTION 4: SET LOGIC (EMAIL DOMAINS)")

    # Set comprehension: unique domains of users with valid emails
    domains = {email.split("@")[1] for name, email, age in unique_rows if email != ""}
    banned_domains = {"spam-mail.com", "tempmail.org", "fakeinbox.net"}

    print(f"Unique domains      : {sorted(domains)}")
    print(f"Banned domains      : {sorted(banned_domains)}")
    print(f"Intersection (banned domains FOUND in data): {sorted(domains.intersection(banned_domains))}")
    print(f"Difference   (allowed domains)              : {sorted(domains.difference(banned_domains))}")
    print(f"Union (all domains known)                   : {sorted(domains.union(banned_domains))}")

    banned_users = [name for name, email, age in unique_rows
                    if email != "" and email.split("@")[1] in banned_domains]
    allowed_rows = [row for row in unique_rows
                    if not (row[1] != "" and row[1].split("@")[1] in banned_domains)]
    print(f"\nUsers with banned domains (flagged): {banned_users}")
    print(f"Users kept after filtering         : {[row[0] for row in allowed_rows]}")

    # ============================================================
    # SECTION 5: DICTIONARIES and dictionary comprehensions
    # ============================================================
    print_section("SECTION 5: DICTIONARY MAPPING")

    # name -> age (only users with a valid age who are not banned)
    age_map = {name: age for name, email, age in allowed_rows if age is not None}
    print(f"Name -> Age mapping : {age_map}")

    # Dictionary comprehension: True when the user is over the config threshold
    over_threshold = {name: age > age_threshold for name, age in age_map.items()}
    print(f"Over {age_threshold}? mapping   : {over_threshold}")

    # Group users by email domain
    users_by_domain = {}
    for name, email, age in allowed_rows:
        domain = email.split("@")[1] if email != "" else "(no email)"
        users_by_domain.setdefault(domain, []).append(name)

    print("\nUsers grouped by domain:")
    for domain, members in sorted(users_by_domain.items()):
        print(f"  {domain:<14}: {', '.join(members)}")

    # Final formatted summary using .items()
    print("\n" + "-" * 44)
    print(f"{'FINAL SUMMARY':^44}")
    print("-" * 44)
    print(f"{'Name':<18}{'Age':<6}{'Over ' + str(age_threshold) + '?':<10}")
    print("-" * 44)
    for name, age in age_map.items():
        status = "Yes" if over_threshold[name] else "No"
        print(f"{name:<18}{age:<6}{status:<10}")
    print("-" * 44)

    average_age = sum(age_map.values()) / len(age_map)
    print(f"Users analysed : {len(age_map)}")
    print(f"Average age    : {average_age:.1f}")
    print(f"Oldest user    : {max(age_map, key=age_map.get)} ({max(age_map.values())})")
    print(f"Youngest user  : {min(age_map, key=age_map.get)} ({min(age_map.values())})")
    print(f"Users over {age_threshold}  : {sum(over_threshold.values())}")


if __name__ == "__main__":
    main()
