# Day 007: Comprehensions (List, Dict, Set) & Generator Expressions

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Write idiomatic, concise **list comprehensions** with filtering and transformation clauses.
2. Build lookup maps and invert key-value relationships using **dict comprehensions**.
3. Deduplicate and collect unique elements via **set comprehensions**.
4. Understand memory trade-offs between eager collections and lazy **generator expressions** (`(...)`).
5. Process high-throughput log streams using chained comprehension transformations.

---

## Theory Summary

### 1. Comprehension Syntax
```python
# List Comprehension: [transform(x) for x in iterable if condition(x)]
error_codes = [log["status"] for log in logs if log["status"] >= 400]

# Dict Comprehension: {key_expr: val_expr for item in iterable}
user_id_map = {user["id"]: user["username"] for user in users}

# Set Comprehension: {transform(x) for x in iterable}
unique_ip_addresses = {log["ip"] for log in logs}

# Generator Expression (Memory Efficient & Lazy):
bytes_gen = (log["bytes_sent"] for log in logs)
total_bytes = sum(bytes_gen)  # Doesn't allocate list in RAM!
```

---

## Daily Project: High-Throughput Log Line Parser & Filter Engine

Develop an analytics pipeline that transforms raw web server log strings into structured records, performs multi-criteria filtering, and aggregates key service metrics using comprehensions.

### Project Requirements:
1. `parse_log_lines(lines: list[str]) -> list[dict[str, Any]]`: Parse raw Apache/Nginx format string into structured dictionaries using list comprehension.
2. `filter_errors_by_service(parsed_logs: list[dict[str, Any]], min_status: int = 400) -> list[dict[str, Any]]`: Extract error logs via comprehension.
3. `calculate_endpoint_frequency(parsed_logs: list[dict[str, Any]]) -> dict[str, int]`: Build endpoint count map via dict comprehension.
4. `get_unique_ip_set(parsed_logs: list[dict[str, Any]]) -> set[str]`: Extract unique IP addresses via set comprehension.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_007_comprehensions/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_007_comprehensions/main.py
   ```
