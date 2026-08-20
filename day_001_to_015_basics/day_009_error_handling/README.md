# Day 009: Robust Error Handling & Custom Exceptions

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Master Python's full exception handling structure: `try`, `except`, `else`, and `finally`.
2. Navigate Python's built-in exception hierarchy (`Exception`, `ValueError`, `KeyError`, `TypeError`, `OSError`).
3. Define clean, domain-specific **custom exception classes** with meaningful metadata.
4. Chain exceptions cleanly using `raise CustomException(...) from original_error` to preserve root-cause stack traces (PEP 3134).
5. Build defensive batch validation pipelines that collect and report errors without crashing services.

---

## Theory Summary

### 1. The Full `try / except / else / finally` Pattern
```python
try:
    file = open("data.csv", "r")
    data = file.read()
except FileNotFoundError as err:
    print(f"File missing: {err}")
else:
    # Executes ONLY if try block succeeded without exceptions
    process_data(data)
finally:
    # ALWAYS executes, regardless of errors (resource cleanup)
    if 'file' in locals() and not file.closed:
        file.close()
```

### 2. Custom Exception Hierarchy
```python
class PipelineError(Exception):
    """Base exception for all pipeline errors."""
    pass

class ValidationError(PipelineError):
    """Raised when record data fails validation rules."""
    def __init__(self, field: str, message: str, invalid_value: Any = None) -> None:
        super().__init__(f"Validation failed for field '{field}': {message}")
        self.field = field
        self.invalid_value = invalid_value
```

---

## Daily Project: Resilient File & Input Validation Pipeline

Build an ingestion engine that validates batch JSON/dict payloads, isolates corrupted entries using custom exceptions, and outputs a structured validation audit report with succeeded vs rejected records.

### Project Requirements:
1. Define custom exceptions: `PipelineError`, `ValidationError`, `MissingFieldError`, `TypeConstraintError`.
2. `validate_user_record(record: dict[str, Any]) -> dict[str, Any]`: Validate required fields (`id`, `username`, `age`, `email`), verify types, check age range (0 to 120), and validate email format.
3. `process_record_batch(batch: list[dict[str, Any]]) -> dict[str, Any]`: Process records batch, separating valid records from failed records with specific error reasons.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_009_error_handling/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_009_error_handling/main.py
   ```
