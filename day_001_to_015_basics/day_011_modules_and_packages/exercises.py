"""Day 011: Modules, Packages & Virtual Environments

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_011_modules_and_packages/test_solution.py -v
"""

from __future__ import annotations

import math


def calculate_mean(data: list[float] | tuple[float, ...]) -> float:
    """Calculate arithmetic mean.

    Requirements:
    - If data is empty: raise ValueError("Cannot calculate mean of empty data sequence.")
    - Return sum(data) / len(data) as a float.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_median(data: list[float] | tuple[float, ...]) -> float:
    """Calculate median value.

    Requirements:
    - If data is empty: raise ValueError("Cannot calculate median of empty data sequence.")
    - Sort a copy of data.
    - If odd length: return middle element as float.
    - If even length: return average of two middle elements as float.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_variance(data: list[float] | tuple[float, ...], is_sample: bool = True) -> float:
    """Calculate variance.

    Requirements:
    - If is_sample and len(data) < 2: raise ValueError("Sample variance requires at least 2 data points.")
    - If not is_sample and len(data) < 1: raise ValueError.
    - mean = calculate_mean(data)
    - divisor = (len(data) - 1) if is_sample else len(data)
    - Return sum((x - mean)**2 for x in data) / divisor as float.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_std_dev(data: list[float] | tuple[float, ...], is_sample: bool = True) -> float:
    """Calculate standard deviation as math.sqrt(calculate_variance(data, is_sample))."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_z_scores(data: list[float] | tuple[float, ...]) -> list[float]:
    """Calculate standardized Z-scores: (x - mean) / std_dev.

    Requirements:
    - If len(data) < 2: raise ValueError.
    - std = calculate_std_dev(data, is_sample=True)
    - If std == 0.0: raise ValueError.
    - Return [round((x - mean) / std, 3) for x in data].
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
