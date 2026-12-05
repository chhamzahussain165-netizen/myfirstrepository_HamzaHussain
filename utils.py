"""Utility helpers used across modules.

Contains grade conversion, plotting, and input validation.
"""

import matplotlib.pyplot as plt


# mapping for grade conversion
_GRADE_MAP = {
    "A+": 90,
    "A": 85,
    "B": 75,
    "C": 65,
    "D": 55,
    "F": 40,
}


def grade_to_numeric(grade: str) -> int:
    """Convert a letter grade to its numeric equivalent.

    Args:
        grade: uppercase string like 'A+', 'B', etc.

    Returns:
        numeric score. If unrecognized, returns 0.
    """
    return _GRADE_MAP.get(grade.upper(), 0)


def display_bar_graph(subjects, scores, title="Performance"):
    """Create and show a bar graph of scores by subject."""
    plt.figure(figsize=(8, 4))
    plt.bar(subjects, scores, color="skyblue")
    plt.title(title)
    plt.xlabel("Subjects")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.show()


def get_valid_grade(prompt: str) -> str:
    """Prompt until a valid grade is entered."""
    while True:
        val = input(prompt).strip().upper()
        if val in _GRADE_MAP:
            return val
        print("Invalid grade. Please enter one of:", ", ".join(_GRADE_MAP.keys()))


def get_nonempty_input(prompt: str) -> str:
    """Ensure the user does not submit an empty string."""
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("Input cannot be empty.")
