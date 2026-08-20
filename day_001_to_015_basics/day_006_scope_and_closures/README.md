# Day 006: Scope, Namespaces & Closures

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Understand Python's **LEGB** variable resolution order (Local -> Enclosing -> Global -> Built-in).
2. Use `nonlocal` and `global` appropriately to mutate variables across scope boundaries.
3. Understand and construct **closures** that capture and preserve private state in memory.
4. Build function factories to create customized, reusable callable instances without classes.
5. Implement a sliding-window rate limiter closure for protecting backend APIs from abuse.

---

## Theory Summary

### 1. The LEGB Scope Hierarchy
When Python encounters a variable name, it searches in this exact order:
1. **L (Local)**: Defined inside the current function/lambda.
2. **E (Enclosing)**: Defined in any enclosing nested functions (from inner to outer).
3. **G (Global)**: Defined at top-level module scope.
4. **B (Built-in)**: Built-in names (`len`, `range`, `ValueError`).

### 2. Closures & `nonlocal`
A closure is a function object that remembers values in enclosing scopes even if they are no longer in memory:
```python
def make_accumulator(initial: float = 0.0):
    total = initial

    def add(amount: float) -> float:
        nonlocal total  # Required to rebind the enclosing variable
        total += amount
        return total

    return add

acc = make_accumulator(100.0)
print(acc(25.0))  # 125.0
print(acc(50.0))  # 175.0
```

---

## Daily Project: State-Preserving Rate Limiter & Counter Closure

Build a suite of functional factory closures, including a stateful ID generator and a timestamped sliding-window rate limiter closure.

### Project Requirements:
1. `create_counter(initial_value: int = 0, step: int = 1) -> Callable[[], int]`: Factory creating a stateful counter incremented on every call.
2. `create_accumulator(start: float = 0.0) -> Callable[[float], float]`: Factory maintaining a running sum.
3. `create_rate_limiter(max_requests: int, window_seconds: float) -> Callable[[float | None], bool]`: Closure that allows at most `max_requests` within a sliding window of `window_seconds`. Returns `True` if request is allowed, `False` if rate-limited.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_006_scope_and_closures/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_006_scope_and_closures/main.py
   ```
