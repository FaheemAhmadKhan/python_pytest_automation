"""
Automated tests for validators.py, written with Pytest.
Run them with:  pytest

Notice each function is tested with BOTH positive cases (valid input)
and negative cases (invalid input) -- that's how a tester catches bugs.
"""

from validators import is_even, is_in_range, is_valid_email, is_strong_password


# ---- is_even ----
def test_is_even_with_even_number():
    assert is_even(4) == True

def test_is_even_with_odd_number():
    assert is_even(7) == False


# ---- is_in_range ----
def test_in_range_value_inside():
    assert is_in_range(5, 1, 10) == True

def test_in_range_value_on_boundary():
    # Boundary Value Analysis: test the exact edge of the range
    assert is_in_range(10, 1, 10) == True

def test_in_range_value_outside():
    assert is_in_range(11, 1, 10) == False


# ---- is_valid_email ----
def test_valid_email():
    assert is_valid_email("faheem@test.com") == True

def test_email_missing_at_symbol():
    assert is_valid_email("faheemtest.com") == False

def test_email_missing_domain_dot():
    assert is_valid_email("faheem@testcom") == False


# ---- is_strong_password ----
def test_strong_password():
    assert is_strong_password("Secret123") == True

def test_password_too_short():
    assert is_strong_password("Sec12") == False

def test_password_without_a_digit():
    assert is_strong_password("password") == False
