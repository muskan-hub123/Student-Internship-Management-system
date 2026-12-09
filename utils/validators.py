import re
from datetime import date


EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def validate_name(name):
    """Allow letters, spaces, apostrophes, periods and hyphens."""
    value = (name or "").strip()
    return (
        len(value) >= 2
        and all(ch.isalpha() or ch in " .'-" for ch in value)
        and any(ch.isalpha() for ch in value)
    )


def validate_email(email):
    return bool(EMAIL_PATTERN.fullmatch((email or "").strip()))


def validate_password(password):
    """Require at least 8 characters, one letter and one digit."""
    value = password or ""
    return (
        len(value) >= 8
        and any(ch.isalpha() for ch in value)
        and any(ch.isdigit() for ch in value)
    )


def validate_deadline(value):
    """Accept YYYY-MM-DD dates that are today or in the future."""
    if not value:
        return True, ""
    try:
        deadline = date.fromisoformat(value.strip())
    except ValueError:
        return False, "Deadline must use YYYY-MM-DD format (for example, 2026-12-31)."
    if deadline < date.today():
        return False, "Deadline cannot be in the past."
    return True, ""


def validate_stipend(value):
    """Allow blank, descriptive values, or non-negative numeric amounts."""
    value = (value or "").strip()
    if not value:
        return True, ""
    # Keep flexible text such as 'Negotiable' or 'Unpaid'; reject negative numbers.
    numeric = value.replace(",", "").replace("PKR", "").replace("Rs.", "").replace("Rs", "").strip()
    try:
        amount = float(numeric)
    except ValueError:
        return True, ""
    if amount < 0:
        return False, "Stipend cannot be negative."
    return True, ""


def validate_internship(
    title, description, stipend="", deadline="",
    location="", duration=""
):
    title = (title or "").strip()
    description = (description or "").strip()
    location = (location or "").strip()
    duration = (duration or "").strip()

    if not title:
        return False, "Internship title is required."
    if len(title) < 3:
        return False, "Internship title must be at least 3 characters."
    if len(title) > 100:
        return False, "Internship title cannot exceed 100 characters."
    if not description:
        return False, "Internship description is required."
    if len(description) < 10:
        return False, "Description must be at least 10 characters."
    if len(description) > 2000:
        return False, "Description cannot exceed 2000 characters."
    if len(location) > 100:
        return False, "Location cannot exceed 100 characters."
    if len(duration) > 50:
        return False, "Duration cannot exceed 50 characters."

    valid, message = validate_stipend(stipend)
    if not valid:
        return valid, message
    return validate_deadline(deadline)
