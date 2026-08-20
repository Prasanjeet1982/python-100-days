"""Day 007 Test Suite: Comprehensions & Generator Syntax

Tests reference implementation (main.py) and verifies list, dict, and set comprehensions
along with generator expression latency calculations.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_007_comprehensions import main as ref_solution

try:
    from day_001_to_015_basics.day_007_comprehensions import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore

SAMPLE_RAW_LOGS = [
    "192.168.1.10 GET /api/v1/auth 200 12.5",
    "192.168.1.11 POST /api/v1/login 401 25.0",
    "192.168.1.10 GET /api/v1/dashboard 200 45.0",
    "10.0.0.5 GET /api/v1/users 500 120.0",
    "192.168.1.12 GET /api/v1/dashboard 200 35.0",
    "corrupted line with insufficient fields",
]


# ---------------------------------------------------------------------------
# Parser & List Comprehension Tests
# ---------------------------------------------------------------------------


def test_parse_single_log_line_valid_and_invalid() -> None:
    """Test parsing single line success and malformed string handling."""
    parsed = ref_solution.parse_single_log_line("10.0.0.1 GET /health 200 5.2")
    assert parsed is not None
    assert parsed["ip"] == "10.0.0.1"
    assert parsed["method"] == "GET"
    assert parsed["endpoint"] == "/health"
    assert parsed["status"] == 200
    assert parsed["response_time_ms"] == 5.2

    assert ref_solution.parse_single_log_line("bad line") is None


def test_parse_log_lines_filters_invalid() -> None:
    """Verify parse_log_lines successfully discards corrupted lines."""
    records = ref_solution.parse_log_lines(SAMPLE_RAW_LOGS)
    assert len(records) == 5  # 5 valid lines out of 6


def test_filter_errors() -> None:
    """Verify error extraction by status threshold."""
    records = ref_solution.parse_log_lines(SAMPLE_RAW_LOGS)
    errors = ref_solution.filter_errors(records, min_status=400)
    assert len(errors) == 2
    assert {e["status"] for e in errors} == {401, 500}


# ---------------------------------------------------------------------------
# Dict & Set Comprehension Tests
# ---------------------------------------------------------------------------


def test_calculate_endpoint_frequency() -> None:
    """Verify endpoint counts generated via dict comprehension."""
    records = ref_solution.parse_log_lines(SAMPLE_RAW_LOGS)
    freq = ref_solution.calculate_endpoint_frequency(records)

    assert freq["/api/v1/dashboard"] == 2
    assert freq["/api/v1/auth"] == 1
    assert freq["/api/v1/login"] == 1
    assert freq["/api/v1/users"] == 1


def test_get_unique_ip_set() -> None:
    """Verify unique IP extraction via set comprehension."""
    records = ref_solution.parse_log_lines(SAMPLE_RAW_LOGS)
    unique_ips = ref_solution.get_unique_ip_set(records)

    assert unique_ips == {"192.168.1.10", "192.168.1.11", "10.0.0.5", "192.168.1.12"}


def test_calculate_average_response_time() -> None:
    """Test average response time computation via generator expression."""
    records = ref_solution.parse_log_lines(SAMPLE_RAW_LOGS)
    # (12.5 + 25.0 + 45.0 + 120.0 + 35.0) / 5 = 237.5 / 5 = 47.5
    avg_latency = ref_solution.calculate_average_response_time(records)
    assert avg_latency == 47.5
