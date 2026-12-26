"""279. Perfect Squares (Medium) - https://leetcode.com/problems/perfect-squares/

Constraints: 1 <= n <= 1e4.
"""
import math

TITLE = "279. Perfect Squares"
SIGNATURE = "numSquares(n: int) -> int"

MAXN = 10**4


def tests(rng):
    cases = [12, 13]  # LeetCode examples
    cases += range(1, 201)
    cases += [9999, MAXN, 7168, 9975, 9801, 9802]
    cases += [rng.randint(200, MAXN) for _ in range(20)]
    return [(n,) for n in cases]


def bench(rng):
    # The DP fills the whole table up to n.
    return [(MAXN - k,) for k in range(3)]


def _is_square(n):
    return math.isqrt(n) ** 2 == n


def reference(n):
    """Legendre and Lagrange: 4 only for 4^a * (8b + 7)."""
    if _is_square(n):
        return 1
    if any(_is_square(n - i * i) for i in range(1, math.isqrt(n) + 1)):
        return 2
    while n % 4 == 0:
        n //= 4
    return 4 if n % 8 == 7 else 3
