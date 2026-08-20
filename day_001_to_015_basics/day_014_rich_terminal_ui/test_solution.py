"""Day 014 Test Suite: Rich Terminal UIs

Tests reference implementation (main.py) and verifies styling thresholds,
table construction, and alert panel rendering.
"""

from __future__ import annotations

import pytest
from rich.table import Table

from day_001_to_015_basics.day_014_rich_terminal_ui import main as ref_solution

try:
    from day_001_to_015_basics.day_014_rich_terminal_ui import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Threshold & Style Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("usage", "expected_tag", "expected_label"),
    [
        (15.0, "green", "NOMINAL"),
        (69.9, "green", "NOMINAL"),
        (70.0, "yellow", "ELEVATED"),
        (84.9, "yellow", "ELEVATED"),
        (85.0, "bold red", "CRITICAL"),
        (99.9, "bold red", "CRITICAL"),
    ],
)
def test_get_metric_style(usage: float, expected_tag: str, expected_label: str) -> None:
    """Verify threshold tags and status labels."""
    tag, label = ref_solution.get_metric_style(usage)
    assert tag == expected_tag
    assert label == expected_label


# ---------------------------------------------------------------------------
# Table & Panel Construction Tests
# ---------------------------------------------------------------------------


def test_build_metrics_table() -> None:
    """Test generating a rich table with multiple server rows."""
    servers = [
        {"id": "srv-1", "host": "10.0.0.1", "cpu_pct": 20.0, "ram_pct": 30.0, "disk_pct": 40.0},
        {"id": "srv-2", "host": "10.0.0.2", "cpu_pct": 88.0, "ram_pct": 75.0, "disk_pct": 60.0},
    ]

    table = ref_solution.build_metrics_table(servers)
    assert isinstance(table, Table)
    assert len(table.rows) == 2


def test_format_alert_summary() -> None:
    """Test alert panel generation."""
    servers = [
        {"id": "srv-1", "host": "10.0.0.1", "cpu_pct": 20.0, "ram_pct": 30.0, "disk_pct": 40.0},
        {"id": "srv-2", "host": "10.0.0.2", "cpu_pct": 90.0, "ram_pct": 50.0, "disk_pct": 50.0},
    ]
    panel = ref_solution.format_alert_summary(servers)
    assert panel.border_style == "red"  # Critical node detected
