"""
Day 13 — Submission & Review System
Cybersecurity Training Program
No external libraries required.
"""

import os
from datetime import datetime

# ── File paths ──────────────────────────────────────────────────────────────
REPORTS_FILE     = "reports.txt"
REVIEWS_FILE     = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

HOMEWORK_TARGET  = 3   # minimum improvement goals required

OWASP_LINK = "https://owasp.org/www-community/Vulnerability_Disclosure"


# ── Helpers ──────────────────────────────────────────────────────────────────

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def count_lines(filepath):
    """Return number of non-empty lines in a file."""
    if not os.path.exists(filepath):
        return 0
    with open(filepath, "r") as f:
        return sum(1 for line in f if line.strip())


def next_report_number():
    return count_lines(REPORTS_FILE) + 1


def progress_bar(current, target, width=20):
    filled = int(width * min(current, target) / target)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {current}/{target}"


def input_required(prompt):
    """Keep asking until user gives a non-empty answer."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ⚠  This field is required. Please enter a value.")


def input_score():
    """Ask for a score between 1 and 10."""
    while True:
        raw = input("  Score (1–10): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= 10:
            return int(raw)
        print("  ⚠  Please enter a number between 1 and 10.")


def pause():
    input("\nPress Enter to return to the menu...")


# ── F1 — Submit Report ───────────────────────────────────────────────────────

def submit_report():
    print("\n" + "="*50)
    print("  SUBMIT REPORT")
    print("="*50)

    num      = next_report_number()
    name     = input_required("  Your name        : ")
    scope    = input_required("  Target scope     : ")
    tools    = input_required("  Tools used       : ")
    finding  = input_required("  Key finding      : ")
    impact   = input_required("  Impact summary   : ")

    line = (
        f"[REPORT #{num}] | {timestamp()} | Student: {name} | "
        f"Scope: {scope} | Tools: {tools} | "
        f"Finding: {finding} | Impact: {impact}\n"
    )

    with open(REPORTS_FILE, "a") as f:
        f.write(line)

    print(f"\n  [OK] Report #{num} saved successfully!")
    pause()


# ── F2 — View All Reports ────────────────────────────────────────────────────

def view_reports():
    print("\n" + "="*50)
    print("  ALL REPORTS")
    print("="*50)

    if not os.path.exists(REPORTS_FILE) or count_lines(REPORTS_FILE) == 0:
        print("  No reports submitted yet.")
        pause()
        return

    with open(REPORTS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split("|")]
            print()
            for part in parts:
                print(f"  {part}")
            print("  " + "-"*46)

    pause()


# ── F3 — Add Peer Review ─────────────────────────────────────────────────────

def add_review():
    print("\n" + "="*50)
    print("  ADD PEER REVIEW")
    print("="*50)

    total = count_lines(REPORTS_FILE)
    if total == 0:
        print("  No reports available to review.")
        pause()
        return

    print(f"  Reports available: #1 – #{total}")
    while True:
        raw = input("  Enter report number to review: ").strip()
        if raw.isdigit() and 1 <= int(raw) <= total:
            report_num = int(raw)
            break
        print(f"  ⚠  Please enter a number between 1 and {total}.")

    reviewer  = input_required("  Your name            : ")
    well_done = input_required("  What was done well   : ")
    improve   = input_required("  What needs improvement: ")
    score     = input_score()

    line = (
        f"[REVIEW] | {timestamp()} | For Report #{report_num} | "
        f"Reviewer: {reviewer} | Well done: {well_done} | "
        f"Improve: {improve} | Score: {score}/10\n"
    )

    with open(REVIEWS_FILE, "a") as f:
        f.write(line)

    print(f"\n  [OK] Review for Report #{report_num} saved!")
    pause()


# ── F4 — View All Reviews ────────────────────────────────────────────────────

def view_reviews():
    print("\n" + "="*50)
    print("  ALL PEER REVIEWS")
    print("="*50)

    if not os.path.exists(REVIEWS_FILE) or count_lines(REVIEWS_FILE) == 0:
        print("  No reviews submitted yet.")
        pause()
        return

    with open(REVIEWS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split("|")]
            print()
            for part in parts:
                print(f"  {part}")
            print("  " + "-"*46)

    pause()


# ── F5 — Add Improvement Goal ────────────────────────────────────────────────

def add_improvement():
    print("\n" + "="*50)
    print("  ADD IMPROVEMENT GOAL")
    print("="*50)

    current = count_lines(IMPROVEMENTS_FILE)
    print(f"  Goals logged so far : {current}")
    print(f"  Homework target     : {HOMEWORK_TARGET}–5 goals")
    print()

    name = input_required("  Your name  : ")
    goal = input_required("  Your goal  : ")

    line = f"[GOAL #{current+1}] | {timestamp()} | Student: {name} | Goal: {goal}\n"

    with open(IMPROVEMENTS_FILE, "a") as f:
        f.write(line)

    new_count = current + 1
    print(f"\n  [OK] Goal #{new_count} saved!")

    if new_count < HOMEWORK_TARGET:
        remaining = HOMEWORK_TARGET - new_count
        print(f"  [!]  You need {remaining} more goal(s) to meet the homework target.")
    else:
        print(f"  [*]  Homework target reached! Keep going if you have more goals.")

    pause()


# ── F6 — View Improvement Goals ──────────────────────────────────────────────

def view_improvements():
    print("\n" + "="*50)
    print("  IMPROVEMENT GOALS")
    print("="*50)

    count = count_lines(IMPROVEMENTS_FILE)

    if count == 0:
        print("  No improvement goals logged yet.")
        print(f"  [!]  Homework target: log {HOMEWORK_TARGET}-5 goals after mentor feedback.")
        pause()
        return

    with open(IMPROVEMENTS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split("|")]
            print()
            for part in parts:
                print(f"  {part}")
            print("  " + "-"*46)

    print()
    if count < HOMEWORK_TARGET:
        print(f"  [!]  Homework reminder: you need {HOMEWORK_TARGET - count} more goal(s) to meet the target.")
    else:
        print(f"  [OK] Homework target met ({count} goals logged).")

    pause()


# ── F7 — Class Dashboard ─────────────────────────────────────────────────────

def class_dashboard():
    print("\n" + "="*50)
    print("  CLASS DASHBOARD")
    print("="*50)

    r = count_lines(REPORTS_FILE)
    rv = count_lines(REVIEWS_FILE)
    g = count_lines(IMPROVEMENTS_FILE)

    print(f"\n  Reports submitted : {r}")
    print(f"  Peer reviews      : {rv}")
    print(f"  Improvement goals : {g}")

    print(f"\n  Homework progress ({HOMEWORK_TARGET}-5 goals):")
    print(f"  {progress_bar(g, 5)}")

    if g < HOMEWORK_TARGET:
        print(f"  [!]  Class needs {HOMEWORK_TARGET - g} more goal(s) to hit minimum target.")
    elif g < 5:
        print(f"  [OK] Minimum target met. Aim for 5 for full credit!")
    else:
        print(f"  [*]  Full homework target reached!")

    print(f"\n  OWASP Reference:")
    print(f"      {OWASP_LINK}")

    pause()


# ── Main Menu ─────────────────────────────────────────────────────────────────

MENU = """
+------------------------------------------+
|  Day 13 - Submission & Review System     |
+------------------------------------------+
|  1. Submit Report                        |
|  2. View All Reports                     |
|  3. Add Peer Review                      |
|  4. View All Reviews                     |
|  5. Add Improvement Goal                 |
|  6. View Improvement Goals               |
|  7. Class Dashboard                      |
|  8. Exit                                 |
+------------------------------------------+
"""

ACTIONS = {
    "1": submit_report,
    "2": view_reports,
    "3": add_review,
    "4": view_reviews,
    "5": add_improvement,
    "6": view_improvements,
    "7": class_dashboard,
}


def main():
    while True:
        print(MENU)
        choice = input("  Choose an option (1–8): ").strip()

        if choice == "8":
            print("\n  Goodbye! Keep hacking ethically.\n")
            break
        elif choice in ACTIONS:
            ACTIONS[choice]()
        else:
            print("  ⚠  Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
