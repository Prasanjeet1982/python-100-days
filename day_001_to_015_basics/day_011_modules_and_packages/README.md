# Day 011: Modules, Packages & Virtual Environments

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Organize Python codebases into cohesive **modules** (`.py` files) and **packages** (directories with `__init__.py`).
2. Control public API surfaces using the **`__all__`** export list.
3. Understand module resolution mechanisms: `sys.path`, `PYTHONPATH`, and relative vs absolute imports.
4. Build reusable mathematical and descriptive statistical functions from scratch without third-party dependencies.
5. Compute means, medians, variance, sample standard deviation, and Z-score normalizations.

---

## Theory Summary

### 1. The `__all__` Export Variable
Defining `__all__` in `__init__.py` or module files specifies which symbols are exported when a user writes `from package import *`:
```python
# stats.py
__all__ = ["calculate_mean", "calculate_median", "calculate_standard_deviation"]

def calculate_mean(values: list[float]) -> float:
    return sum(values) / len(values)
```

---

## Daily Project: Modular Math & Statistical Utility Library

Build a zero-dependency numerical statistics package that implements core statistical formulas, data normalization, and outlier detection routines.

### Project Requirements:
1. `calculate_mean(data: list[float]) -> float`: Compute arithmetic mean.
2. `calculate_median(data: list[float]) -> float`: Compute middle value (averaging middle pair for even lengths).
3. `calculate_variance(data: list[float], is_sample: bool = True) -> float`: Compute variance ($N-1$ denominator for sample, $N$ for population).
4. `calculate_std_dev(data: list[float], is_sample: bool = True) -> float`: Square root of variance.
5. `calculate_z_scores(data: list[float]) -> list[float]`: Transform data into standardized Z-scores ($z = (x - \mu) / \sigma$).

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_011_modules_and_packages/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_0011_modules_and_packages/main.py
   ```
