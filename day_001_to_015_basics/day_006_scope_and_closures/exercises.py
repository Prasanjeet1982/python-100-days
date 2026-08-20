"""Day 006: Scope, Namespaces & Closures

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_006_scope_and_closures/test_solution.py -v
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Any


def create_counter(initial_value: int = 0, step: int = 1) -> Callable[[], int]:
    """Create a stateful closure counter that increments by step on every invocation.

    Requirements:
    - Encapsulate variable `current = initial_value`.
    - Inner function increments `current` by `step` using `nonlocal` and returns the new integer.
    - Return the inner function.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def create_accumulator(start: float = 0.0) -> Callable[[float], float]:
    """Create an accumulator closure maintaining a continuous running sum.

    Requirements:
    - Encapsulate variable `total = start`.
    - Inner function adds `delta` to `total` using `nonlocal` and returns round(total, 4).
    - Return the inner function.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def create_rate_limiter(
    max_requests: int,
    window_seconds: float,
) -> Callable[[float | None], bool]:
    """Construct a sliding-window rate limiter closure.

    Requirements:
    - If max_requests < 1: raise ValueError("max_requests must be at least 1.")
    - If window_seconds <= 0: raise ValueError("window_seconds must be positive.")
    - Encapsulate a list of timestamps `request_timestamps = []`.
    - Inner function accepts `current_time: float | None = None`.
      - If current_time is None, use time.time().
      - Filter `request_timestamps` to keep only timestamps > (now - window_seconds).
      - If len(request_timestamps) < max_requests:
        - Append `now` to `request_timestamps` and return True.
      - Else return False.
    - Return the inner function.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
