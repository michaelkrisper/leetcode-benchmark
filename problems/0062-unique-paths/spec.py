"""62. Unique Paths (Medium) - https://leetcode.com/problems/unique-paths/

Constraints: 1 <= m, n <= 100, the answer is at most 2e9.
"""
from math import comb

TITLE = "62. Unique Paths"
SIGNATURE = "uniquePaths(m: int, n: int) -> int"

LIMIT = 2 * 10**9
PAIRS = [(m, n) for m in range(1, 101) for n in range(1, 101) if comb(m + n - 2, m - 1) <= LIMIT]


def tests(rng):
    # LeetCode examples, then every valid input
    return [(3, 7), (3, 2)] + PAIRS


def bench(rng):
    # The answer limit keeps the grid small (e.g. 17 x 18 or 7 x 100), so use many calls with large grids.
    large = [(m, n) for m, n in PAIRS if m * n >= 200]
    return [rng.choice(large) for _ in range(6000)]


def reference(m, n):
    return comb(m + n - 2, m - 1)
