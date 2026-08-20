"""Day 007: Comprehensions (List, Dict, Set) & Generator Expressions

Reference Implementation: High-Throughput Log Line Parser & Filter Engine
Demonstrates list comprehensions, dict comprehensions, set comprehensions,
generator expressions, and metrics aggregation in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def parse_single_log_line(line: str) -> dict[str, Any] | None:
    """Parse a single space-delimited log line into a structured record.

    Format: "<IP> <METHOD> <ENDPOINT> <STATUS_CODE> <RESPONSE_TIME_MS>"
    Example: "192.168.1.1 GET /api/v1/users 200 45.2"

    Args:
        line: Raw log line string.

    Returns:
        Dictionary of parsed fields, or None if malformed.
    """
    parts = line.strip().split()
    if len(parts) < 5:
        return None

    try:
        return {
            "ip": parts[0],
            "method": parts[1].upper(),
            "endpoint": parts[2],
            "status": int(parts[3]),
            "response_time_ms": float(parts[4]),
        }
    except (ValueError, IndexError):
        return None


def parse_log_lines(lines: list[str]) -> list[dict[str, Any]]:
    """Parse multiple log lines using list comprehension, filtering out invalid lines.

    Args:
        lines: List of raw string log lines.

    Returns:
        List of valid parsed log dictionaries.
    """
    parsed_candidates = [parse_single_log_line(line) for line in lines if line.strip()]
    return [record for record in parsed_candidates if record is not None]


def filter_errors(
    parsed_logs: list[dict[str, Any]],
    min_status: int = 400,
) -> list[dict[str, Any]]:
    """Extract error log entries (status >= min_status) using list comprehension.

    Args:
        parsed_logs: List of parsed log dictionaries.
        min_status: Minimum HTTP status code threshold (default: 400).

    Returns:
        List of matching error log dictionaries.
    """
    return [log for log in parsed_logs if log.get("status", 0) >= min_status]


def calculate_endpoint_frequency(parsed_logs: list[dict[str, Any]]) -> dict[str, int]:
    """Aggregate total request counts per endpoint using dict comprehension.

    Args:
        parsed_logs: List of parsed log dictionaries.

    Returns:
        Dictionary mapping endpoint path to request count.
    """
    endpoints = [log["endpoint"] for log in parsed_logs if "endpoint" in log]
    return {ep: endpoints.count(ep) for ep in set(endpoints)}


def get_unique_ip_set(parsed_logs: list[dict[str, Any]]) -> set[str]:
    """Extract set of all unique client IP addresses using set comprehension.

    Args:
        parsed_logs: List of parsed log dictionaries.

    Returns:
        Set of unique IP strings.
    """
    return {log["ip"] for log in parsed_logs if "ip" in log}


def calculate_average_response_time(parsed_logs: list[dict[str, Any]]) -> float:
    """Compute average latency using a memory-efficient generator expression.

    Args:
        parsed_logs: List of parsed log dictionaries.

    Returns:
        Average latency in milliseconds rounded to 2 decimal places.
    """
    if not parsed_logs:
        return 0.0

    # Generator expression (evaluates lazily on iteration)
    times_gen = (log["response_time_ms"] for log in parsed_logs if "response_time_ms" in log)
    total_time = sum(times_gen)
    return round(total_time / len(parsed_logs), 2)


def interactive_cli() -> None:
    """Run an interactive log analysis demonstration."""
    sample_logs = [
        "192.168.1.10 GET /api/v1/auth 200 12.5",
        "192.168.1.11 POST /api/v1/login 401 25.1",
        "192.168.1.10 GET /api/v1/dashboard 200 45.8",
        "10.0.0.5 GET /api/v1/users 500 120.4",
        "192.168.1.12 GET /api/v1/dashboard 200 38.2",
        "invalid_log_entry_here",
    ]

    print("\n📊 --- 100 Days of Python: Day 007 Log Parser Engine --- 📊\n")
    parsed = parse_log_lines(sample_logs)
    print(f"Parsed {len(parsed)} valid log records from {len(sample_logs)} lines.")

    unique_ips = get_unique_ip_set(parsed)
    print(f"Unique IPs ({len(unique_ips)}): {unique_ips}")

    freq = calculate_endpoint_frequency(parsed)
    print(f"Endpoint Frequency: {freq}")

    errors = filter_errors(parsed)
    print(f"Errors detected ({len(errors)}): {[e['endpoint'] for e in errors]}")

    avg_latency = calculate_average_response_time(parsed)
    print(f"Average Response Time: {avg_latency} ms\n")


if __name__ == "__main__":
    interactive_cli()
