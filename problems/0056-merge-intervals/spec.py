"""56. Merge Intervals (Medium) - https://leetcode.com/problems/merge-intervals/

Constraints: 1 <= n <= 1e4, 0 <= start <= end <= 1e4. Any order of the merged intervals is accepted.
"""
import functools
from itertools import accumulate

TITLE = "56. Merge Intervals"
SIGNATURE = "merge(intervals: int[][]) -> int[][]"

MAXN = 10**4
LIM = 10**4


def _intervals(rng, n, longest, lim=LIM):
    out = []
    for _ in range(n):
        start = rng.randint(0, lim)
        out.append([start, min(lim, start + rng.randint(0, longest))])
    return out


def tests(rng):
    cases = [
        # LeetCode examples
        [[1, 3], [2, 6], [8, 10], [15, 18]],
        [[1, 4], [4, 5]],
        [[4, 7], [1, 4]],
        # edge cases
        [[0, 0]],
        [[1, 1], [1, 1]],
        [[1, 2], [3, 4]],
        [[1, 4], [2, 3]],
        [[1, 4], [0, 4]],
        [[1, 4], [0, 0]],
        [[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]],
        [[0, LIM], [LIM, LIM], [0, 0]],
        [[5, 5], [5, 6], [4, 5]],
        [[0, LIM]] * MAXN,
        [[i, i] for i in range(MAXN)],
    ]
    for _ in range(300):
        lim = rng.choice([10, 100, LIM])
        cases.append(_intervals(rng, rng.randint(1, 60), rng.choice([1, 3, lim // 10, lim]), lim))
    return [(c,) for c in cases]


def bench(rng):
    # Max size in random order, so sorting dominates; short intervals leave many groups.
    return [(_intervals(rng, MAXN, (1, 2, 5)[k % 3]),) for k in range(24)]


@functools.cache
def _covered(intervals):
    """Runs of covered points on a grid of half units (so [1,2] and [3,4] stay separate)."""
    diff = [0] * (2 * LIM + 2)
    for start, end in intervals:
        diff[2 * start] += 1
        diff[2 * end + 1] -= 1
    out, begin = [], None
    for x, depth in enumerate(accumulate(diff)):
        if depth and begin is None:
            begin = x // 2
        elif not depth and begin is not None:
            out.append([begin, (x - 1) // 2])
            begin = None
    return out


def check(args, got):
    if not (isinstance(got, list) and all(isinstance(i, list) and all(type(x) is int for x in i) for i in got)):
        return "expected a list of intervals"
    want = _covered(tuple(map(tuple, args[0])))
    return sorted(got) == want or f"expected {len(want)} intervals {want[:5]}..."
