# Day 014: Rich Terminal UIs with Rich & Click

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Build beautiful, modern terminal user interfaces using the **`rich`** library.
2. Render formatted tables with custom column headers, alignments, and borders (`rich.table.Table`).
3. Display stylized containers and status banners using `rich.panel.Panel`.
4. Apply dynamic status styling based on metric thresholds (e.g. green for normal, yellow for warning, red for critical).
5. Build live progress bars and spinners for long-running workflows.

---

## Theory Summary

### 1. The `rich.table.Table` API
```python
from rich.console import Console
from rich.table import Table

console = Console()
table = Table(title="Server Telemetry", border_style="cyan")
table.add_column("Node ID", style="bold white")
table.add_column("CPU Usage", justify="right")
table.add_column("Status", justify="center")

table.add_row("srv-01", "[green]24.5%[/green]", "[bold green]HEALTHY[/bold green]")
console.print(table)
```

---

## Daily Project: System Resource & Performance Terminal Dashboard

Build a terminal telemetry monitor that formats server resource metrics into rich interactive tables and threshold-alert panels.

### Project Requirements:
1. `get_metric_style(usage_percent: float) -> tuple[str, str]`: Return `(style_tag, status_label)` based on threshold (< 70% nominal green, 70-85% warning yellow, >= 85% critical red).
2. `build_metrics_table(servers: list[dict[str, Any]]) -> Table`: Generate a formatted `rich.table.Table` with server resource utilization.
3. `format_alert_summary(servers: list[dict[str, Any]]) -> Panel`: Generate a stylized `rich.panel.Panel` summarizing critical and elevated nodes.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_014_rich_terminal_ui/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_014_rich_terminal_ui/main.py
   ```
