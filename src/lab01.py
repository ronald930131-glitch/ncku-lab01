"""Lab 01 public functions.

Implement the published contract without changing the function names or
parameters. Keep this module free of input(), print(), files, and UI code.
"""


def classify_score(score: int) -> str:
    """Return ``red``, ``amber``, or ``green`` for a score from 0 to 100."""
    if isinstance(score, bool) or not isinstance(score, int):
        raise TypeError("score must be an int (bool is excluded)")

    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100 inclusive")

    if score <= 59:
        return "red"
    elif score <= 79:
        return "amber"
    else:
        return "green"


def format_student_record(name: str, score: int) -> str:
    """Return ``<trimmed name> | <score> | <classification>``."""
    if not isinstance(name, str):
        raise TypeError("name must be a str")

    trimmed_name = name.strip()
    if not trimmed_name:
        raise ValueError("name must not be empty or whitespace only")

    classification = classify_score(score)
    return f"{trimmed_name} | {score} | {classification}"
