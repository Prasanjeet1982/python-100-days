"""Day 007: Comprehensions (List, Dict, Set) & Generator Expressions

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_007_comprehensions/test_solution.py -v
"""

from __future__ import annotations

from typing import Any


def parse_single_log_line(line: str) -> dict[str, Any] | None:
    """Parse a single space-delimited log line into a dictionary.

    Format: "<IP> <METHOD> <ENDPOINT> <STATUS_CODE> <RESPONSE_TIME_MS>"
    Requirements:
    - Split line by whitespace.
    - If length < 5, return None.
    - Extract and convert types: ip (str), method (uppercase str), endpoint (str),
      status (int), response_time_ms (float).
    - If casting fails, catch ValueError/IndexError and return None.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def parse_log_lines(lines: list[str]) -> list[dict[str, Any]]:
    """Parse multiple log lines using list comprehension, filtering out None records.

    Requirements:
    - Use a list comprehension to parse each non-empty line using parse_single_log_line().
    - Filter out None results.
    - Return list of valid dicts.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def filter_errors(
    parsed_logs: list[dict[str, Any]],
    min_status: int = 400,
) -> list[dict[str, Any]]:
    """Extract error log entries (status >= min_status) using list comprehension.

    Requirements:
    - Use a list comprehension with an `if` condition on `log["status"] >= min_status`.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_endpoint_frequency(parsed_logs: list[dict[str, Any]]) -> dict[str, int]:
    """Aggregate total request counts per endpoint using dict comprehension.

    Requirements:
    - Extract endpoints list.
    - Use dict comprehension: {ep: endpoints.count(ep) for ep in set(endpoints)}.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def get_unique_ip_set(parsed_logs: list[dict[str, Any]]) -> set[str]:
    """Extract set of all unique client IP addresses using set comprehension.

    Requirements:
    - Use set comprehension: {log["ip"] for log in parsed_logs if "ip" in log}.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
