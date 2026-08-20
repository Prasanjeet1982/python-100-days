# Day 003: Loops, Iterators & List Sequences

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Iterate over sequences efficiently using `for` loops, `while` loops, and `range()`.
2. Access element indices and items simultaneously using `enumerate()`.
3. Combine multiple parallel sequences using `zip()`.
4. Perform advanced list operations: slicing (`[start:stop:step]`), concatenation, mutating methods (`append`, `extend`, `pop`, `sort`).
5. Understand the difference between mutable `list` and immutable `tuple` structures.
6. Generate cryptographically secure random sequences using Python's standard `secrets` library.
7. Compute information entropy and audit security policies on strings.

---

## Theory Summary

### 1. The `for` Loop and Iteration Helpers
Python's `for` loop iterates directly over any iterable:
```python
chars = ["A", "b", "9", "!"]

# Using enumerate for index-value pairs:
for idx, char in enumerate(chars, start=1):
    print(f"{idx}: {char}")

# Using zip for parallel iteration:
names = ["alpha", "beta", "gamma"]
values = [10, 20, 30]
for name, val in zip(names, values):
    print(f"{name} -> {val}")
```

### 2. Slicing & List Manipulation
```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
evens = numbers[::2]       # [0, 2, 4, 6, 8]
reversed_copy = numbers[::-1] # [9, 8, 7, ..., 0]
```

### 3. Cryptographic Randomness vs Pseudo-Randomness
- `random` module: Fast, pseudo-random (Mersenne Twister), **insecure** for cryptographic keys and passwords.
- `secrets` module: Uses OS-level CSPRNG (`os.urandom`), **secure** for generating authentication secrets, tokens, and passwords.

### 4. Password Entropy Formula
$$E = L \times \log_2(R)$$
Where:
- $L$ = Length of the password.
- $R$ = Size of the character pool (e.g. 26 lowercase + 26 uppercase + 10 digits + 32 special = 94).

---

## Daily Project: Cryptographic Password Generator & Strength Auditor

Build a security utility that generates cryptographically strong passwords conforming to complex character constraints and audits existing passwords for entropy, diversity, and vulnerability.

### Project Requirements:
1. `generate_secure_password(...) -> str`: Generate password meeting minimum counts of uppercase, lowercase, digits, and special characters, randomly shuffled.
2. `calculate_entropy(password: str) -> float`: Calculate Shannon password entropy in bits.
3. `audit_password_strength(password: str) -> dict[str, Any]`: Return security score, strength tier (`Weak`, `Moderate`, `Strong`, `Very Strong`), entropy, and improvement suggestions.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_003_loops_and_lists/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_003_loops_and_lists/main.py
   ```
