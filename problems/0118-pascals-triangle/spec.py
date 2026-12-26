"""118. Pascal's Triangle (Easy) - https://leetcode.com/problems/pascals-triangle/

Constraints: 1 <= numRows <= 30.
"""
import math

TITLE = "118. Pascal's Triangle"
SIGNATURE = "generate(numRows: int) -> list<list<int>>"

MAXN = 30


def tests(rng):
    return [(n,) for n in [5, 1] + list(range(2, MAXN + 1))]


def bench(rng):
    # Only 30 inputs exist; repeat the largest one (465 cells).
    return [(MAXN,)] * 5000


def reference(numRows):
    return [[math.comb(n, k) for k in range(n + 1)] for n in range(numRows)]
