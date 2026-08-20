# Day 005: Functions, Parameter Contracts & Defaults

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Define expressive function signatures in modern Python using **positional-only** (`/`) and **keyword-only** (`*`) syntax.
2. Accept arbitrary positional arguments (`*args`) and keyword arguments (`**kwargs`).
3. Avoid the classic **mutable default argument trap** (`def func(items=[])`) by using `None` defaults and sentinel patterns.
4. Apply docstring best practices (Google / PEP 257 format) with strict type hints.
5. Decompose complex financial algorithms into pure, testable functional components.

---

## Theory Summary

### 1. Modern Parameter Syntax
Python 3.8+ introduced positional-only markers (`/`):
```python
def transfer(amount: float, /, account_id: str, *, fee: float = 0.0, memo: str = "") -> dict:
    # amount: MUST be passed positionally -> transfer(100.0, "acc_123")
    # account_id: can be passed positionally or by keyword
    # fee, memo: MUST be passed as keyword arguments -> fee=5.0, memo="invoice"
    pass
```

### 2. The Mutable Default Argument Bug
In Python, default argument expressions are evaluated **once** when the function is defined, NOT each time it is called:
```python
# ❌ BUGGY: All callers share the exact same list object in memory!
def log_event(event: str, history: list = []):
    history.append(event)
    return history

#  CORRECT & SAFE:
def log_event(event: str, history: list[str] | None = None) -> list[str]:
    if history is None:
        history = []
    history.append(event)
    return history
```

---

## Daily Project: Multi-Unit Financial Conversion & Currency Suite

Build a currency conversion engine that supports fee structures, multi-currency batch conversions (`*target_currencies`), custom rate overrides (`**custom_rates`), and conversion audit logging.

### Project Requirements:
1. `convert_currency(amount: float, rate: float, /, *, fee_pct: float = 0.0, min_fee: float = 0.0) -> tuple[float, float]`: Return `(converted_amount, total_fee)` using positional-only amount and rate, keyword-only fee parameters.
2. `batch_convert(base_amount: float, base_currency: str, *target_currencies: str, custom_rates: dict[str, float] | None = None, **extra_rates: float) -> dict[str, float]`: Convert `base_amount` across multiple target currencies combining default and kwargs rates.
3. `record_transaction(tx_id: str, amount: float, currency: str, ledger: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]`: Append transaction to ledger safely without mutable default pitfalls.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_005_functions_and_args/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_005_functions_and_args/main.py
   ```
