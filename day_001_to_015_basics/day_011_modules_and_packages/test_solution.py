"""Day 011 Test Suite: Modules, Packages & Statistical Utilities

Tests reference implementation (main.py) and verifies mean, median,
sample/population variance, standard deviation, and Z-score standardization.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_011_modules_and_packages import main as ref_solution

try:
    from day_001_to_015_basics.day_011_modules_and_packages import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Mean & Median Tests
# ---------------------------------------------------------------------------


def test_calculate_mean() -> None:
    """Verify arithmetic mean calculation."""
    assert ref_solution.calculate_mean([10.0, 20.0, 30.0]) == 20.0
    assert ref_solution.calculate_mean([5.0]) == 5.0


def test_calculate_median_odd_and_even() -> None:
    """Verify median on odd and even sequence lengths."""
    assert ref_solution.calculate_median([3.0, 1.0, 2.0]) == 2.0  # Odd: [1, 2, 3] -> 2
    assert ref_solution.calculate_median([1.0, 2.0, 3.0, 4.0]) == 2.5  # Even: (2 + 3)/2 = 2.5


def test_empty_sequence_raises() -> None:
    """Verify empty input raises ValueError."""
    with pytest.raises(ValueError, match="empty data sequence"):
        ref_solution.calculate_mean([])

    with pytest.raises(ValueError, match="empty data sequence"):
        ref_solution.calculate_median([])


# ---------------------------------------------------------------------------
# Variance & Standard Deviation Tests
# ---------------------------------------------------------------------------


def test_calculate_variance_and_std_dev() -> None:
    """Verify sample variance and standard deviation calculations."""
    # Data: [2, 4, 4, 4, 5, 5, 7, 9]. Mean = 5.0
    # Sample Variance: 32 / (8 - 1) = 32 / 7 ≈ 4.5714
    data = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
    sample_var = ref_solution.calculate_variance(data, is_sample=True)
    assert sample_var == pytest.approx(4.5714, rel=1e-3)

    sample_std = ref_solution.calculate_std_dev(data, is_sample=True)
    assert sample_std == pytest.approx(2.138, rel=1e-3)


# ---------------------------------------------------------------------------
# Z-Score Tests
# ---------------------------------------------------------------------------


def test_calculate_z_scores() -> None:
    """Verify Z-score values have zero mean and unit variance."""
    data = [10.0, 20.0, 30.0]  # Mean = 20, Sample Std = 10.0
    z = ref_solution.calculate_z_scores(data)
    assert z == [-1.0, 0.0, 1.0]


def test_z_scores_zero_variance_raises() -> None:
    """Verify identical data (zero std dev) raises ValueError."""
    with pytest.raises(ValueError, match="Standard deviation is zero"):
        ref_solution.calculate_z_scores([5.0, 5.0, 5.0])
