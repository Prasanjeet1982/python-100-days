"""Day 012 Test Suite: Date, Time & Timezone Management

Tests reference implementation (main.py) and verifies ISO 8601 parsing,
IANA timezone conversion, working hours detection, and multi-zone meeting scheduling.
"""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

import pytest

from day_001_to_015_basics.day_012_datetime_and_timezones import main as ref_solution

try:
    from day_001_to_015_basics.day_012_datetime_and_timezones import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Parsing & Conversion Tests
# ---------------------------------------------------------------------------


def test_parse_iso_datetime_utc_z() -> None:
    """Verify ISO 8601 string with 'Z' is parsed as UTC-aware datetime."""
    dt = ref_solution.parse_iso_datetime("2026-06-15T12:30:00Z")
    assert dt.tzinfo is not None
    assert dt.hour == 12
    assert dt.minute == 30


def test_convert_timezone() -> None:
    """Verify translation from UTC to New York (EDT: UTC-4)."""
    utc_dt = datetime(2026, 6, 15, 16, 0, tzinfo=ZoneInfo("UTC"))
    ny_dt = ref_solution.convert_timezone(utc_dt, "America/New_York")

    assert ny_dt.hour == 12  # 16:00 UTC is 12:00 PM EDT
    assert ny_dt.minute == 0


def test_convert_timezone_invalid_raises() -> None:
    """Verify invalid timezone name raises ValueError."""
    utc_dt = datetime(2026, 6, 15, 12, 0, tzinfo=ZoneInfo("UTC"))
    with pytest.raises(ValueError, match="Invalid IANA timezone"):
        ref_solution.convert_timezone(utc_dt, "Mars/Olympus_Mons")


# ---------------------------------------------------------------------------
# Working Hours & Global Schedule Tests
# ---------------------------------------------------------------------------


def test_is_within_working_hours() -> None:
    """Verify working hours detection on weekdays and weekends."""
    # Tuesday 14:00 (In hours)
    weekday_work = datetime(2026, 6, 16, 14, 0, tzinfo=ZoneInfo("UTC"))
    assert ref_solution.is_within_working_hours(weekday_work) is True

    # Tuesday 22:00 (Night, out of hours)
    weekday_night = datetime(2026, 6, 16, 22, 0, tzinfo=ZoneInfo("UTC"))
    assert ref_solution.is_within_working_hours(weekday_night) is False

    # Sunday 14:00 (Weekend)
    sunday_dt = datetime(2026, 6, 21, 14, 0, tzinfo=ZoneInfo("UTC"))
    assert ref_solution.is_within_working_hours(sunday_dt) is False


def test_schedule_global_meeting() -> None:
    """Test multi-zone meeting feasibility."""
    # 14:00 UTC on a Wednesday
    # NY (10:00 - YES), London (15:00 - YES), Tokyo (23:00 - NO)
    result = ref_solution.schedule_global_meeting(
        "2026-06-17T14:00:00Z",
        ["America/New_York", "Europe/London", "Asia/Tokyo"],
    )

    assert result["is_feasible_for_all"] is False
    tz_map = {p["timezone"]: p["is_working_hours"] for p in result["participants"]}
    assert tz_map["America/New_York"] is True
    assert tz_map["Europe/London"] is True
    assert tz_map["Asia/Tokyo"] is False
