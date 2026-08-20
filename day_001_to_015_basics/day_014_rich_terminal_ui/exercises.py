"""Day 014: Rich Terminal UIs with Rich & Click

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_0014_rich_terminal_ui/test_solution.py -v
"""

from __future__ import annotations

from typing import Any
from rich.panel import Panel
from rich.table import Table


def get_metric_style(usage_percent: float) -> tuple[str, str]:
    """Determine terminal color tag and label based on resource usage.

    Requirements:
    - If usage_percent < 70.0: return ("green", "NOMINAL")
    - If 70.0 <= usage_percent < 85.0: return ("yellow", "ELEVATED")
    - If usage_percent >= 85.0: return ("bold red", "CRITICAL")
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def build_metrics_table(servers: list[dict[str, Any]]) -> Table:
    """Construct a rich Table displaying multi-server telemetry metrics.

    Requirements:
    - Create a Table with title and columns ("Node ID", "Hostname / IP", "CPU %", "RAM %", "Disk %", "Overall Health").
    - Add rows for each server using get_metric_style() colors.
    - Return the Table object.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
