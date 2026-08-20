"""Day 011: Modules, Packages & Virtual Environments

Reference Implementation: Modular Math & Statistical Utility Library
Demonstrates modular decomposition, __all__ exports, and descriptive statistics
(mean, median, variance, standard deviation, Z-scores) in Python 3.11+.
"""

from __future__ import annotations

import math
import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

__all__ = [
    "calculate_mean",
    "calculate_median",
    "calculate_variance",
    "calculate_std_dev",
    "calculate_z_scores",
    "generate_statistical_summary",
]


def calculate_mean(data: list[float] | tuple[float, ...]) -> float:
    """Calculate arithmetic mean (average) of a sequence of numbers.

    Args:
        data: Sequence of numbers.

    Returns:
        Mean as a float.

    Raises:
        ValueError: If data sequence is empty.
    """
    if not data:
        raise ValueError("Cannot calculate mean of empty data sequence.")
    return float(sum(data) / len(data))


def calculate_median(data: list[float] | tuple[float, ...]) -> float:
    """Calculate the median (middle element or average of two middle elements).

    Args:
        data: Sequence of numbers.

    Returns:
        Median as a float.

    Raises:
        ValueError: If data is empty.
    """
    if not data:
        raise ValueError("Cannot calculate median of empty data sequence.")

    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 != 0:
        return float(sorted_data[mid])
    else:
        return float((sorted_data[mid - 1] + sorted_data[mid]) / 2.0)


def calculate_variance(data: list[float] | tuple[float, ...], is_sample: bool = True) -> float:
    """Calculate the statistical variance of numerical data.

    Args:
        data: Sequence of numbers.
        is_sample: If True, uses sample variance (denominator N-1).
                   If False, uses population variance (denominator N).

    Returns:
        Variance as a float.

    Raises:
        ValueError: If data is empty or if is_sample=True with fewer than 2 elements.
    """
    n = len(data)
    if is_sample and n < 2:
        raise ValueError("Sample variance requires at least 2 data points.")
    if not is_sample and n < 1:
        raise ValueError("Population variance requires at least 1 data point.")

    mean = calculate_mean(data)
    sum_squared_diffs = sum((x - mean) ** 2 for x in data)
    divisor = (n - 1) if is_sample else n
    return float(sum_squared_diffs / divisor)


def calculate_std_dev(data: list[float] | tuple[float, ...], is_sample: bool = True) -> float:
    """Calculate standard deviation (square root of variance).

    Args:
        data: Sequence of numbers.
        is_sample: If True, uses sample variance.

    Returns:
        Standard deviation as a float.
    """
    return float(math.sqrt(calculate_variance(data, is_sample=is_sample)))


def calculate_z_scores(data: list[float] | tuple[float, ...]) -> list[float]:
    """Calculate standardized Z-scores for each data point: z = (x - mean) / std_dev.

    Args:
        data: Sequence of numbers.

    Returns:
        List of Z-scores rounded to 3 decimal places.

    Raises:
        ValueError: If data has fewer than 2 elements or standard deviation is 0.
    """
    if len(data) < 2:
        raise ValueError("Z-score calculation requires at least 2 data points.")

    mean = calculate_mean(data)
    std = calculate_std_dev(data, is_sample=True)

    if std == 0.0:
        raise ValueError("Standard deviation is zero; cannot compute Z-scores (all values identical).")

    return [round((x - mean) / std, 3) for x in data]


def generate_statistical_summary(data: list[float]) -> dict[str, Any]:
    """Generate a comprehensive statistical metrics dictionary."""
    return {
        "count": len(data),
        "mean": round(calculate_mean(data), 2),
        "median": round(calculate_median(data), 2),
        "sample_std_dev": round(calculate_std_dev(data, is_sample=True), 2),
        "min": min(data),
        "max": max(data),
    }


def interactive_cli() -> None:
    """Run an interactive stats utility demo."""
    sample_scores = [78.0, 85.0, 92.0, 65.0, 88.0, 95.0, 72.0, 84.0]
    print("\n📐 --- 100 Days of Python: Day 011 Statistical Suite --- 📐\n")
    print(f"Dataset: {sample_scores}")

    summary = generate_statistical_summary(sample_scores)
    for k, v in summary.items():
        print(f"  • {k.replace('_', ' ').title():<18}: {v}")

    z_scores = calculate_z_scores(sample_scores)
    print(f"\nStandardized Z-Scores:\n  {z_scores}\n")


if __name__ == "__main__":
    interactive_cli()
