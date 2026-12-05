"""Module for FSC student guidance.

Determines subjects based on selected field, collects grades, analyzes
performance, and suggests university programs using rule-based logic.
"""

from utils import grade_to_numeric, display_bar_graph, get_valid_grade, get_nonempty_input


def run():
    print("\n-- FSC Student Guidance --")

    field = _select_field()
    subjects = _subjects_for_field(field)

    grades = {}
    for subj in subjects:
        grades[subj] = get_valid_grade(f"Enter grade for {subj} (A+,A,B,C,D,F): ")

    domain = get_nonempty_input("Enter your domain of interest: ")

    scores = [grade_to_numeric(g) for g in grades.values()]
    display_bar_graph(subjects, scores, title=f"FSC Performance ({field})")

    dominant = subjects[scores.index(max(scores))]
    print(f"\nDominant subject: {dominant}")

    recommendation = _recommend_program(field, grades)
    print(f"Suggested university program: {recommendation}")
    print(f"(Domain of interest was: {domain})")


def _select_field():
    options = ["Pre-Medical", "Pre-Engineering", "ICS", "FA", "Commerce"]
    print("Choose your FSC field:")
    for idx, opt in enumerate(options, start=1):
        print(f"{idx} - {opt}")
    while True:
        choice = input("Field number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Invalid selection.")


def _subjects_for_field(field):
    mapping = {
        "Pre-Medical": ["Biology", "Chemistry", "Physics", "English"],
        "Pre-Engineering": ["Mathematics", "Physics", "Chemistry", "English"],
        "ICS": ["Computer", "Mathematics", "Physics", "English"],
        "FA": ["English", "Civics", "History", "Sociology"],
        "Commerce": ["Accounting", "Economics", "Business Math", "English"],
    }
    return mapping[field]


def _recommend_program(field, grades):
    num = {subj: grade_to_numeric(g) for subj, g in grades.items()}
    # simple rules
    if field == "Pre-Medical":
        if num.get("Biology", 0) >= 85:
            return "MBBS"
        return "BSc in Biology"
    if field == "Pre-Engineering":
        if num.get("Mathematics", 0) >= 85:
            return "Engineering"
        return "BS Mathematics"
    if field == "ICS":
        if num.get("Computer", 0) >= 80:
            return "BS Computer Science"
        return "BS Software Engineering"
    if field == "FA":
        return "BS English"
    if field == "Commerce":
        if num.get("Accounting", 0) >= 80:
            return "BBA"
        return "B.Com"
    return "General Studies"
