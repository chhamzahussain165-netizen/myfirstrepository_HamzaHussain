"""Module for Matric student guidance.

Asks for grade inputs, analyzes strengths, displays a graph, and
recommends a stream based on simple rules.
"""

from utils import grade_to_numeric, display_bar_graph, get_valid_grade, get_nonempty_input


def run():
    """Execute the matric guidance workflow."""
    print("\n-- Matric Student Guidance --")

    subjects = ["English", "Mathematics", "Physics", "Chemistry", "Biology", "Computer"]
    grades = {}

    for subj in subjects:
        grades[subj] = get_valid_grade(f"Enter grade for {subj} (A+,A,B,C,D,F): ")

    domain = get_nonempty_input("Enter your domain of interest: ")

    # convert to numeric scores
    scores = [grade_to_numeric(g) for g in grades.values()]

    # determine strongest and weakest
    max_idx = scores.index(max(scores))
    min_idx = scores.index(min(scores))
    strongest = subjects[max_idx]
    weakest = subjects[min_idx]

    print(f"\nStrongest subject: {strongest}")
    print(f"Weakest subject: {weakest}")

    # display bar graph
    display_bar_graph(subjects, scores, title="Matric Performance")

    # rule-based recommendation
    recommendation = _recommend_stream(grades)
    print(f"\nBased on your grades, recommended stream: {recommendation}")
    print(f"(Domain of interest was: {domain})")


def _recommend_stream(grades):
    """Return one of the five streams using simple rule logic."""
    # compute average numeric score for certain groups
    num = {subj: grade_to_numeric(g) for subj, g in grades.items()}

    if num["Biology"] >= 80 and num["Chemistry"] >= 80:
        return "Pre-Medical"
    if num["Mathematics"] >= 80 and num["Physics"] >= 80:
        return "Pre-Engineering"
    if num["Computer"] >= 75 and num["Mathematics"] >= 75:
        return "ICS"
    # Matric inputs do not include Civics, so use English strength for FA.
    if num["English"] >= max(num.values()):
        return "FA"
    # fallback commerce if business-friendly grades
    if num["English"] >= 70 and num["Mathematics"] >= 65:
        return "Commerce"

    return "General"  # in case none match
