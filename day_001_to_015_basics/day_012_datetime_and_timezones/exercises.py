"""Day 012: Date, Time & Timezone Management

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_012_datetime_and_timezones/test_solution.py -v
"""

from __future__ import annotations

from datetime import datetime, time
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def parse_iso_datetime(iso_string: str, default_tz: str = "UTC") -> datetime:
    """Parse an ISO 8601 string into a timezone-aware datetime object.

    Requirements:
    - Replace trailing 'Z' with '+00:00'.
    - Use datetime.fromisoformat().
    - If naive (tzinfo is None), replace tzinfo with ZoneInfo(default_tz).
    - Return aware datetime.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def convert_timezone(dt: datetime, target_tz_name: str) -> datetime:
    """Convert an aware datetime into a target IANA timezone.

    Requirements:
    - If dt.tzinfo is None: raise ValueError("Cannot convert naive datetime.").
    - Wrap ZoneInfo lookup in try/except ZoneInfoNotFoundError -> raise ValueError.
    - Return dt.astimezone(target_tz).
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def is_within_working_hours(
    dt: datetime,
    start_hour: int = 9,
    end_hour: int = 18,
    allow_weekends: bool = False,
) -> bool:
    """Check if a localized datetime falls within standard working hours and days.

    Requirements:
    - If not allow_weekends and dt.weekday() >= 5: return False.
    - Check if time(start_hour, 0) <= dt.time() <= time(end_hour, 0).
    - Return boolean.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def schedule_global_meeting(
    utc_time_iso: str,
    participant_timezones: list[str],
    meeting_duration_minutes: int = 60,
) -> dict[str, Any]:
    """Calculate local meeting schedules and verify attendee working hour feasibility.

    Requirements:
    - Parse utc_time_iso using parse_iso_datetime().
    - Convert for each timezone in participant_timezones.
    - Check working hours with is_within_working_hours().
    - Return summary dict with "utc_start_time", "duration_minutes", "is_feasible_for_all", "participants".
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
