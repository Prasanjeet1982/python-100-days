"""Day 006: Scope, Namespaces & Closures

Reference Implementation: State-Preserving Rate Limiter & Counter Closure
Demonstrates LEGB scoping, the nonlocal keyword, closures, function factories,
and a sliding-window rate limiter in Python 3.11+.
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def create_counter(initial_value: int = 0, step: int = 1) -> Callable[[], int]:
    """Create a stateful closure counter that increments by step on every invocation.

    Args:
        initial_value: Starting counter value.
        step: Amount to add per invocation.

    Returns:
        Zero-argument function returning the new integer count.
    """
    current = initial_value

    def counter() -> int:
        nonlocal current
        current += step
        return current

    return counter


def create_accumulator(start: float = 0.0) -> Callable[[float], float]:
    """Create an accumulator closure maintaining a continuous running sum.

    Args:
        start: Starting sum total.

    Returns:
        Function accepting a delta float and returning the updated cumulative sum.
    """
    total = start

    def accumulate(delta: float) -> float:
        nonlocal total
        total += delta
        return round(total, 4)

    return accumulate


def create_rate_limiter(
    max_requests: int,
    window_seconds: float,
) -> Callable[[float | None], bool]:
    """Construct a sliding-window rate limiter closure.

    Args:
        max_requests: Maximum allowed requests in the time window (must be >= 1).
        window_seconds: Window duration in seconds (must be > 0).

    Returns:
        Callable taking an optional explicit timestamp (or defaults to current time)
        and returning True if allowed, False if rejected/throttled.

    Raises:
        ValueError: If max_requests < 1 or window_seconds <= 0.
    """
    if max_requests < 1:
        raise ValueError("max_requests must be at least 1.")
    if window_seconds <= 0:
        raise ValueError("window_seconds must be positive.")

    request_timestamps: list[float] = []

    def allow_request(current_time: float | None = None) -> bool:
        nonlocal request_timestamps
        now = current_time if current_time is not None else time.time()

        # Evict timestamps older than the sliding window
        cutoff = now - window_seconds
        request_timestamps = [ts for ts in request_timestamps if ts > cutoff]

        if len(request_timestamps) < max_requests:
            request_timestamps.append(now)
            return True
        return False

    return allow_request


def create_memoized_calculator(func: Callable[[int], int]) -> Callable[[int], dict[str, Any]]:
    """Wrap a pure computational function with a closure-based memoization cache.

    Args:
        func: Pure integer computation function to wrap.

    Returns:
        A cached callable returning {"result": int, "cached": bool, "cache_size": int}.
    """
    cache: dict[int, int] = {}

    def memoized(arg: int) -> dict[str, Any]:
        if arg in cache:
            return {"result": cache[arg], "cached": True, "cache_size": len(cache)}

        computed = func(arg)
        cache[arg] = computed
        return {"result": computed, "cached": False, "cache_size": len(cache)}

    return memoized


def interactive_cli() -> None:
    """Run an interactive demonstration of closures and rate limiting."""
    print("\n⏱️ --- 100 Days of Python: Day 006 Closures & Rate Limiter --- ⏱️\n")

    # Counter Demo
    counter = create_counter(100, 5)
    print("Counter (start=100, step=5):")
    for _ in range(4):
        print(f"  • Call -> {counter()}")

    # Rate Limiter Demo
    print("\nRate Limiter (Max 3 requests / 5.0 seconds):")
    limiter = create_rate_limiter(max_requests=3, window_seconds=5.0)

    simulated_times = [10.0, 11.0, 12.0, 13.0, 16.0]
    for ts in simulated_times:
        allowed = limiter(ts)
        status = "✅ ALLOWED" if allowed else "⛔ THROTTLED"
        print(f"  • Request at t={ts:.1f}s -> {status}")


if __name__ == "__main__":
    interactive_cli()
