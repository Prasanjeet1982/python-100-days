"""Day 012: Date, Time & Timezone Management

Reference Implementation: Global Meeting Scheduler & Timezone Converter
Demonstrates datetime, timedelta, zoneinfo.ZoneInfo, ISO 8601 parsing,
and working hours compatibility algorithms in Python 3.11+.
"""

from __future__ import annotations

import sys
from datetime import datetime, time
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def parse_iso_datetime(iso_string: str, default_tz: str = "UTC") -> datetime:
    """Parse an ISO 8601 string into a timezone-aware datetime object.

    Args:
        iso_string: ISO format string (e.g. '2026-09-15T14:00:00Z').
        default_tz: Timezone name to assign if naive (default: 'UTC').

    Returns:
        Timezone-aware datetime object.

    Raises:
        ValueError: If string cannot be parsed as valid ISO 8601.
    """
    clean_str = iso_string.strip()
    if clean_str.endswith("Z"):
        clean_str = clean_str[:-1] + "+00:00"

    try:
        dt = datetime.fromisoformat(clean_str)
    except ValueError as err:
        raise ValueError(f"Invalid ISO 8601 datetime format: '{iso_string}'") from err

    if dt.tzinfo is None:
        try:
            tz = ZoneInfo(default_tz)
        except ZoneInfoNotFoundError as tz_err:
            raise ValueError(f"Unknown default timezone: '{default_tz}'") from tz_err
        dt = dt.replace(tzinfo=tz)

    return dt


def convert_timezone(dt: datetime, target_tz_name: str) -> datetime:
    """Convert an aware datetime into a target IANA timezone.

    Args:
        dt: Timezone-aware datetime object.
        target_tz_name: IANA timezone identifier (e.g., 'America/New_York').

    Returns:
        Datetime converted to target timezone.

    Raises:
        ValueError: If target timezone is invalid or input dt is naive.
    """
    if dt.tzinfo is None:
        raise ValueError("Cannot convert naive datetime. Must be timezone-aware.")

    try:
        target_tz = ZoneInfo(target_tz_name.strip())
    except ZoneInfoNotFoundError as err:
        raise ValueError(f"Invalid IANA timezone identifier: '{target_tz_name}'") from err

    return dt.astimezone(target_tz)


def is_within_working_hours(
    dt: datetime,
    start_hour: int = 9,
    end_hour: int = 18,
    allow_weekends: bool = False,
) -> bool:
    """Check if a localized datetime falls within standard working hours and days.

    Args:
        dt: Localized datetime object.
        start_hour: Earliest working hour (e.g., 9 for 09:00).
        end_hour: Latest working hour (e.g., 18 for 18:00).
        allow_weekends: Whether weekend days (Saturday/Sunday) are considered working days.

    Returns:
        True if within working hours, False otherwise.
    """
    # Check weekend (0=Monday, 6=Sunday)
    if not allow_weekends and dt.weekday() >= 5:
        return False

    current_time = dt.time()
    work_start = time(start_hour, 0)
    work_end = time(end_hour, 0)

    return work_start <= current_time <= work_end


def schedule_global_meeting(
    utc_time_iso: str,
    participant_timezones: list[str],
    meeting_duration_minutes: int = 60,
) -> dict[str, Any]:
    """Calculate local meeting schedules and verify attendee working hour feasibility.

    Args:
        utc_time_iso: Proposed start time in ISO 8601 format.
        participant_timezones: List of IANA timezone names for all attendees.
        meeting_duration_minutes: Length of meeting in minutes.

    Returns:
        Dictionary with overall feasibility flag and detailed attendee breakdowns.
    """
    base_dt = parse_iso_datetime(utc_time_iso, default_tz="UTC")
    participants_schedule: list[dict[str, Any]] = []
    all_feasible = True

    for tz_name in participant_timezones:
        local_dt = convert_timezone(base_dt, tz_name)
        in_hours = is_within_working_hours(local_dt)

        if not in_hours:
            all_feasible = False

        participants_schedule.append({
            "timezone": tz_name,
            "local_datetime_iso": local_dt.isoformat(),
            "local_time_display": local_dt.strftime("%Y-%m-%d %I:%M %p (%Z)"),
            "is_working_hours": in_hours,
        })

    return {
        "utc_start_time": base_dt.isoformat(),
        "duration_minutes": meeting_duration_minutes,
        "is_feasible_for_all": all_feasible,
        "participants": participants_schedule,
    }


def interactive_cli() -> None:
    """Run an interactive meeting scheduler demonstration."""
    sample_utc = "2026-10-15T14:00:00Z"  # 14:00 UTC (10 AM EDT, 3 PM BST, 11 PM JST)
    tz_list = [
        "UTC",
        "America/New_York",
        "Europe/London",
        "Asia/Tokyo",
        "Australia/Sydney",
    ]

    print("\n🌐 --- 100 Days of Python: Day 012 Global Meeting Scheduler --- 🌐\n")
    print(f"Proposed Meeting Time: {sample_utc}\n")

    schedule = schedule_global_meeting(sample_utc, tz_list)
    print(f"Feasible for all participants? {'✅ YES' if schedule['is_feasible_for_all'] else '❌ NO (Outside Hours)'}\n")

    for p in schedule["participants"]:
        status = "✅ IN HOURS" if p["is_working_hours"] else "🌙 OUT OF HOURS"
        print(f"  • {p['timezone']:<20}: {p['local_time_display']:<30} [{status}]")
    print()


if __name__ == "__main__":
    interactive_cli()
