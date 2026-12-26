"""70. Climbing Stairs (Easy) - https://leetcode.com/problems/climbing-stairs/

Constraints: 1 <= n <= 45.
"""
from math import comb

TITLE = "70. Climbing Stairs"
SIGNATURE = "climbStairs(n: int) -> int"

MAXN = 45


def tests(rng):
    # LeetCode examples, then every input
    return [(2,), (3,)] + [(n,) for n in range(1, MAXN + 1)]


def bench(rng):
    # At most 45 additions per call, natively some nanoseconds: many calls.
    return [(rng.randint(MAXN - 15, MAXN),) for _ in range(50000)]


def reference(n):
    """Choose which of the n - k moves are the k double steps."""
    return sum(comb(n - k, k) for k in range(n // 2 + 1))
