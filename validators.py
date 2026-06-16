"""
A small set of validation functions.
Each one is simple on purpose so the tests stay clear and readable.
"""


def is_even(number):
    """Return True if the number is even, False if it's odd."""
    return number % 2 == 0


def is_in_range(value, low, high):
    """Return True if value is between low and high (inclusive)."""
    return low <= value <= high


def is_valid_email(email):
    """Basic email check: must contain '@' and a '.' in the domain part."""
    if "@" not in email:
        return False
    local, _, domain = email.partition("@")
    return len(local) > 0 and "." in domain


def is_strong_password(password):
    """A password is 'strong' if it is at least 8 characters
    and contains at least one letter and one digit."""
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    return len(password) >= 8 and has_letter and has_digit
