# Day 001: Variables, Built-in Types & Interactive CLI

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Understand Python's dynamic typing system and inspect variable types using `type()` and `isinstance()`.
2. Master primitive data types: `str`, `int`, `float`, `bool`, and `NoneType`.
3. Safely cast between types (coercion) and handle invalid conversions gracefully.
4. Format strings dynamically using modern Python 3.11+ **f-strings** with precision and formatting specifiers (`:.2f`, `:>20`, etc.).
5. Accept and process user input from the terminal using `input()`.
6. Write clean, modular Python functions with type annotations (`str`, `int`, `float`, `bool`, `dict[str, Any]`).

---

## Theory Summary

### 1. Variables & Memory in Python
In Python, variables are names (references) bound to objects in memory. Python is **dynamically typed** (types are checked at runtime) and **strongly typed** (operations between incompatible types raise errors without explicit conversion).

```python
# Variable assignments
developer_name: str = "Alex Mercer"  # Type annotation (PEP 484)
years_experience: int = 5
hourly_rate_usd: float = 75.50
is_remote: bool = True
```

### 2. Primitive Types & Casting
Explicit type conversions (type casting) convert an object of one type to another:
- `int("42")` -> `42`
- `float("99.95")` -> `99.95`
- `str(100)` -> `"100"`
- `bool(1)` -> `True` (Note: `bool("")`, `bool(0)`, `bool(None)` evaluate to `False`)

### 3. Modern String Interpolation (f-strings)
F-strings provide concise and readable string formatting:
```python
# Number formatting with commas and 2 decimal places:
annual_salary = hourly_rate_usd * 2080
print(f"Annual Compensation: ${annual_salary:,.2f}")
# Output: Annual Compensation: $157,040.00
```

---

## Daily Project: Developer Persona & Tech Stack Profile Generator

Build an interactive command-line tool that gathers developer profile attributes, validates and casts types, computes key engineering metrics (daily earnings, annual projection, seniority tier), and prints a stylized, production-ready terminal card.

### Project Requirements:
1. `classify_experience_tier(years: int | float) -> str`: Return `"Junior"` (< 2 yrs), `"Mid-Level"` (2 to < 5 yrs), `"Senior"` (5 to < 8 yrs), or `"Staff/Principal"` (>= 8 yrs).
2. `calculate_annual_rate(hourly_rate: float, hours_per_week: float = 40.0, weeks_per_year: float = 52.0) -> float`: Compute annual gross earnings.
3. `format_currency(amount: float, symbol: str = "$") -> str`: Format amount with 2 decimal places and thousands separator (e.g., `"$120,500.00"`).
4. `generate_developer_card(profile: dict[str, Any]) -> str`: Produce a formatted multi-line ASCII badge card.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_001_variables_and_types/test_solution.py -v
   ```
3. Run the reference solution to see the finished project in action:
   ```bash
   python day_001_to_015_basics/day_001_variables_and_types/main.py
   ```
