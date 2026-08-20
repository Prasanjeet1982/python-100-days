"""Day 014: Rich Terminal UIs with Rich & Click

Reference Implementation: System Resource & Performance Terminal Dashboard
Demonstrates rich.console, rich.table, rich.panel, dynamic threshold styling,
and system telemetry visualization in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def get_metric_style(usage_percent: float) -> tuple[str, str]:
    """Determine terminal color tag and label based on resource usage.

    Args:
        usage_percent: Percentage value (0.0 to 100.0).

    Returns:
        Tuple of (rich_color_tag, status_label):
        - < 70%: ("green", "NOMINAL")
        - 70% to < 85%: ("yellow", "ELEVATED")
        - >= 85%: ("bold red", "CRITICAL")
    """
    if usage_percent < 70.0:
        return ("green", "NOMINAL")
    elif usage_percent < 85.0:
        return ("yellow", "ELEVATED")
    else:
        return ("bold red", "CRITICAL")


def build_metrics_table(servers: list[dict[str, Any]]) -> Table:
    """Construct a rich Table displaying multi-server telemetry metrics.

    Args:
        servers: List of server dictionaries containing id, host, cpu_pct, ram_pct, disk_pct.

    Returns:
        Configured rich Table object.
    """
    table = Table(
        title="🖥️  Cluster Infrastructure & Telemetry Monitor",
        header_style="bold cyan",
        border_style="bright_blue",
    )

    table.add_column("Node ID", style="bold white", width=12)
    table.add_column("Hostname / IP", style="dim", width=18)
    table.add_column("CPU %", justify="right", width=10)
    table.add_column("RAM %", justify="right", width=10)
    table.add_column("Disk %", justify="right", width=10)
    table.add_column("Overall Health", justify="center", width=14)

    for srv in servers:
        cpu = srv.get("cpu_pct", 0.0)
        ram = srv.get("ram_pct", 0.0)
        disk = srv.get("disk_pct", 0.0)

        cpu_color, _ = get_metric_style(cpu)
        ram_color, _ = get_metric_style(ram)
        disk_color, _ = get_metric_style(disk)

        max_metric = max(cpu, ram, disk)
        overall_color, overall_label = get_metric_style(max_metric)

        table.add_row(
            srv.get("id", "N/A"),
            srv.get("host", "N/A"),
            f"[{cpu_color}]{cpu:.1f}%[/{cpu_color}]",
            f"[{ram_color}]{ram:.1f}%[/{ram_color}]",
            f"[{disk_color}]{disk:.1f}%[/{disk_color}]",
            f"[{overall_color}]{overall_label}[/{overall_color}]",
        )

    return table


def format_alert_summary(servers: list[dict[str, Any]]) -> Panel:
    """Generate a stylized status panel highlighting critical and elevated nodes."""
    critical_nodes = [s["id"] for s in servers if max(s["cpu_pct"], s["ram_pct"], s["disk_pct"]) >= 85.0]
    elevated_nodes = [
        s["id"]
        for s in servers
        if 70.0 <= max(s["cpu_pct"], s["ram_pct"], s["disk_pct"]) < 85.0
    ]

    lines = [
        f"Total Active Nodes: [bold]{len(servers)}[/bold]",
        f"Critical Alerts  : [bold red]{len(critical_nodes)}[/bold red] ({', '.join(critical_nodes) or 'None'})",
        f"Elevated Warnings: [yellow]{len(elevated_nodes)}[/yellow] ({', '.join(elevated_nodes) or 'None'})",
    ]

    panel_style = "red" if critical_nodes else ("yellow" if elevated_nodes else "green")
    return Panel("\n".join(lines), title="System Health Summary", border_style=panel_style)


def interactive_cli() -> None:
    """Run an interactive rich console demonstration."""
    console = Console()

    sample_cluster = [
        {"id": "node-us-01", "host": "10.0.1.10", "cpu_pct": 34.2, "ram_pct": 58.0, "disk_pct": 42.1},
        {"id": "node-us-02", "host": "10.0.1.11", "cpu_pct": 74.8, "ram_pct": 68.5, "disk_pct": 50.0},
        {"id": "node-eu-01", "host": "10.0.2.10", "cpu_pct": 92.5, "ram_pct": 89.1, "disk_pct": 65.0},
        {"id": "node-ap-01", "host": "10.0.3.10", "cpu_pct": 12.0, "ram_pct": 24.5, "disk_pct": 18.0},
    ]

    console.print()
    console.print(build_metrics_table(sample_cluster))
    console.print()
    console.print(format_alert_summary(sample_cluster))
    console.print()


if __name__ == "__main__":
    interactive_cli()
