"""42. Trapping Rain Water (Hard) - https://leetcode.com/problems/trapping-rain-water/

Constraints: 1 <= n <= 2e4, 0 <= height[i] <= 1e5.
"""
from itertools import accumulate

TITLE = "42. Trapping Rain Water"
SIGNATURE = "trap(height: int[]) -> int"

MAXN = 2 * 10**4
MAXH = 10**5


def tests(rng):
    cases = [
        # LeetCode examples
        [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],
        [4, 2, 0, 3, 2, 5],
        # edge cases
        [0],
        [5],
        [1, 2],
        [2, 0, 2],
        [3, 0, 1],
        [1, 0, 3],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [1, 5, 1],
        [5, 5, 5, 5],
        [5, 0, 0, 0, 5],
        [5, 1, 3, 1, 5],
        [MAXH] + [0] * (MAXN - 2) + [MAXH],  # largest possible result, just fits an int32
        [MAXH] * MAXN,
        list(range(MAXN)),
    ]
    for _ in range(200):
        top = rng.choice([1, 3, 20, MAXH])
        cases.append([rng.randint(0, top) for _ in range(rng.randint(1, 200))])
    cases.append([rng.randint(0, MAXH) for _ in range(MAXN)])
    return [(c,) for c in cases]


def bench(rng):
    # Random heights scaled by a hill or a valley, so that both pointers move.
    cases = []
    for k in range(100):
        peak = rng.randrange(1, MAXN - 1)
        slope = [i / peak if i <= peak else (MAXN - i) / (MAXN - peak) for i in range(MAXN)]
        cases.append(([int(rng.randint(0, MAXH) * (s if k % 2 else 1 - s)) for s in slope],))
    return cases


def reference(height):
    left = accumulate(height, max)
    right = reversed(list(accumulate(reversed(height), max)))
    return sum(min(l, r) - h for l, r, h in zip(left, right, height))
