"""Day 006 Test Suite: Scope, Namespaces & Closures

Tests reference implementation (main.py) and verifies state encapsulation,
nonlocal scope mutation, and sliding window rate limiting.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_006_scope_and_closures import main as ref_solution

try:
    from day_001_to_015_basics.day_006_scope_and_closures import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Counter & Accumulator Closure Tests
# ---------------------------------------------------------------------------


def test_create_counter_state_isolation() -> None:
    """Verify counter closures retain independent internal states."""
    c1 = ref_solution.create_counter(initial_value=0, step=1)
    c2 = ref_solution.create_counter(initial_value=100, step=10)

    assert c1() == 1
    assert c1() == 2
    assert c1() == 3

    assert c2() == 110
    assert c2() == 120

    # Ensure c1 was unaffected by c2
    assert c1() == 4


def test_create_accumulator() -> None:
    """Test accumulator closure maintaining running sum with floats."""
    acc = ref_solution.create_accumulator(10.0)
    assert acc(5.5) == 15.5
    assert acc(-3.2) == 12.3
    assert acc(0.0) == 12.3


# ---------------------------------------------------------------------------
# Rate Limiter Closure Tests
# ---------------------------------------------------------------------------


def test_create_rate_limiter_allows_under_threshold() -> None:
    """Verify rate limiter allows requests when under the limit."""
    limiter = ref_solution.create_rate_limiter(max_requests=2, window_seconds=10.0)

    # 1st request at t=1.0 -> Allowed
    assert limiter(1.0) is True
    # 2nd request at t=2.0 -> Allowed
    assert limiter(2.0) is True
    # 3rd request at t=3.0 -> Throttled (2 requests already inside window [1.0, 11.0])
    assert limiter(3.0) is False


def test_create_rate_limiter_window_slide() -> None:
    """Verify rate limiter allows requests after previous window expires."""
    limiter = ref_solution.create_rate_limiter(max_requests=2, window_seconds=5.0)

    assert limiter(10.0) is True
    assert limiter(11.0) is True
    assert limiter(12.0) is False  # Throttled

    # At t=15.1, the t=10.0 request is outside the 5s window (cutoff is 10.1)
    assert limiter(15.1) is True


def test_create_rate_limiter_invalid_inputs_raise() -> None:
    """Verify invalid bounds raise ValueError."""
    with pytest.raises(ValueError, match="at least 1"):
        ref_solution.create_rate_limiter(max_requests=0, window_seconds=5.0)

    with pytest.raises(ValueError, match="positive"):
        ref_solution.create_rate_limiter(max_requests=3, window_seconds=-1.0)
