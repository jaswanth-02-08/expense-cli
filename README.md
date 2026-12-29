# Smart Expense CLI

A clean, modular Python command-line expense tracker with input validation, JSON persistence, and automated `pytest` unit tests.

## Key Engineering Skills Demonstrated
- **Modular Functions & Type Hints:** Pure, reusable functions (`create_expense`, `add_expense`, `get_total`) with Python type annotations.
- **Input Validation:** Explicit `ValueError` guards to reject invalid amounts (`<= 0`).
- **Data Persistence & Error Handling:** Saving/loading records with `json` and handling missing files gracefully via `try / except FileNotFoundError`.
- **Automated Testing:** Unit tests written with `pytest` to verify core logic independently of the CLI loop (`if __name__ == "__main__":`).

## How to Run

```bash
python expense_cli.py
```

## How to Run Tests

```bash
pip install pytest
pytest
```
