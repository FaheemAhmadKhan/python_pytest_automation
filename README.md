# Python Test Automation with Pytest

A small Python project demonstrating **automated unit testing** with [Pytest](https://docs.pytest.org/). It contains a set of simple validation functions and an automated test suite that checks each one with both valid and invalid inputs.

## What this project demonstrates

- Writing **automated tests** with Pytest
- Using **assertions** to check that actual results match expected results
- **Positive and negative testing** (valid input *and* invalid input)
- **Boundary Value Analysis** (testing the exact edge of an allowed range)
- Clean, readable test structure

## Files

| File | What's inside |
|---|---|
| `validators.py` | The functions being tested (even-number check, range check, email check, password strength) |
| `test_validators.py` | 11 automated Pytest tests covering positive and negative cases |
| `requirements.txt` | The one dependency (pytest) |

## The functions tested

- `is_even(number)` — is a number even?
- `is_in_range(value, low, high)` — is a value within a range (inclusive)?
- `is_valid_email(email)` — basic email format check
- `is_strong_password(password)` — at least 8 characters with a letter and a digit

## How to run

```bash
# 1. Install the dependency
pip install -r requirements.txt

# 2. Run the tests
pytest
```

You should see **11 passed**. To see each test by name, run `pytest -v`.

## Example: positive and negative testing

Each function is tested two ways — confirming it works with correct input, and confirming it correctly rejects bad input:

```python
def test_strong_password():
    assert is_strong_password("Secret123") == True   # positive case

def test_password_too_short():
    assert is_strong_password("Sec12") == False       # negative case
```

That positive-and-negative habit is the core of good testing.

---
*Created by Faheem Ahmad Khan as part of building a QA portfolio.*
