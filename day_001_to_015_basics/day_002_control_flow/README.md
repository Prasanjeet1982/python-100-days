# Day 002: Control Flow, Conditional Logic & Comparison Operators

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Master conditional branching with `if`, `elif`, and `else` blocks.
2. Leverage Python's **truthiness** rules and boolean logical operators (`and`, `or`, `not`).
3. Write concise conditional expressions (ternary operator: `x if condition else y`).
4. Implement modern structural pattern matching using Python 3.10+ **`match-case`** statements.
5. Defensively validate numeric bounds and handle edge cases (e.g., zero division, negative values).
6. Implement complex domain business logic cleanly through decomposed functions.

---

## Theory Summary

### 1. Boolean Logic & Short-Circuit Evaluation
Python evaluates logical expressions using short-circuit logic:
```python
# 'or' returns the first truthy value or the last value
active_user = current_user or default_guest

# 'and' returns the first falsy value or the last value
is_eligible = has_account and is_verified and (balance > 0)
```

### 2. Python Truthiness
In Python, the following evaluate to `False` in a boolean context:
- Constants: `None`, `False`
- Zero of any numeric type: `0`, `0.0`, `0j`
- Empty sequences and collections: `""`, `()`, `[]`, `{}`, `set()`
Everything else evaluates to `True`.

### 3. Modern Pattern Matching (`match-case`)
Python 3.10 introduced structural pattern matching:
```python
match membership_tier.lower():
    case "platinum":
        discount = 0.20
    case "gold":
        discount = 0.15
    case "silver":
        discount = 0.10
    case "bronze":
        discount = 0.05
    case _:
        discount = 0.00
```

---

## Daily Project: Smart Bill Splitter & Tiered Loyalty Pricing Engine

Develop an enterprise dining receipt calculator that applies loyalty tier discounts, dynamic service-based tips, regional sales tax, and distributes the final bill evenly among diners with exact rounding reconciliation.

### Project Requirements:
1. `get_loyalty_discount_rate(tier: str) -> float`: Return discount percentage (`0.20` for Platinum, `0.15` for Gold, `0.10` for Silver, `0.05` for Bronze, `0.0` otherwise).
2. `get_recommended_tip_rate(service_rating: str) -> float`: Return tip percentage based on service (`0.25` for "excellent", `0.20` for "good", `0.15` for "fair", `0.10` for "poor").
3. `calculate_bill_breakdown(...) -> dict[str, float]`: Calculate subtotal, discount, discounted subtotal, tax amount, tip amount, grand total, and per-person share.
4. Validate that `subtotal >= 0`, `num_people >= 1`, and `tax_rate >= 0`.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_002_control_flow/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_002_control_flow/main.py
   ```
