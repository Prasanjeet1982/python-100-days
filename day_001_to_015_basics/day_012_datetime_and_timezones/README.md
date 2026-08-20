# Day 012: Date, Time & Timezone Management

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Work with Python's standard `datetime`, `date`, `time`, and `timedelta` classes.
2. Handle IANA timezones accurately using Python's modern **`zoneinfo.ZoneInfo`** library (PEP 615).
3. Safely convert naive timestamps to aware timestamps and translate across international timezones.
4. Parse and serialize ISO 8601 timestamps (`.fromisoformat()` / `.isoformat()`).
5. Build a global meeting scheduler that verifies working hour compatibility across multiple distributed team zones.

---

## Theory Summary

### 1. Naive vs Aware Datetimes
- **Naive**: Contains no timezone information. Ambiguous and prone to silent bugs during daylight saving time (DST) transitions.
- **Aware**: Explicitly tagged with a `tzinfo` (such as `ZoneInfo("America/New_York")`).

```python
from datetime import datetime
from zoneinfo import ZoneInfo

# Create UTC-aware datetime:
utc_time = datetime(2026, 9, 15, 14, 0, tzinfo=ZoneInfo("UTC"))

# Translate seamlessly to London and Tokyo:
london_time = utc_time.astimezone(ZoneInfo("Europe/London"))
tokyo_time = utc_time.astimezone(ZoneInfo("Asia/Tokyo"))
```

---

## Daily Project: Global Meeting Scheduler & Timezone Converter

Build a scheduling engine that calculates local meeting times across international participant timezones and checks if the proposed time falls within standard working hours (09:00 to 18:00) for all attendees.

### Project Requirements:
1. `convert_timezone(dt: datetime, target_tz: str) -> datetime`: Convert any aware datetime to target IANA timezone.
2. `schedule_global_meeting(utc_time_iso: str, participant_timezones: list[str]) -> dict[str, Any]`: Return local datetime strings for each participant and flag whether each person is within working hours (09:00 - 18:00).
3. `is_within_working_hours(dt: datetime, start_hour: int = 9, end_hour: int = 18) -> bool`: Check if a localized datetime is in normal working window.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_012_datetime_and_timezones/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_012_datetime_and_timezones/main.py
   ```
