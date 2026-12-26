"""84. Largest Rectangle in Histogram (Hard) - https://leetcode.com/problems/largest-rectangle-in-histogram/

Constraints: 1 <= n <= 1e5, 0 <= heights[i] <= 1e4.
"""
import functools

TITLE = "84. Largest Rectangle in Histogram"
SIGNATURE = "largestRectangleArea(heights: int[]) -> int"

MAXN = 10**5
MAXH = 10**4


def tests(rng):
    cases = [
        # LeetCode examples
        [2, 1, 5, 6, 2, 3],
        [2, 4],
        # edge cases
        [0],
        [5],
        [0, 0],
        [1, 1],
        [2, 1, 2],
        [4, 2, 0, 3, 2, 5],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 3, 3],
        [0, 9, 0],
        [MAXH] * MAXN,
        [i * MAXH // MAXN for i in range(MAXN)],
        [MAXH - i * MAXH // MAXN for i in range(MAXN)],
        [0, MAXH] * (MAXN // 2),
    ]
    for _ in range(300):
        top = rng.choice([1, 3, 20, MAXH])
        cases.append([rng.randint(0, top) for _ in range(rng.randint(1, 100))])
    cases.append([rng.randint(0, MAXH) for _ in range(MAXN)])
    return [(c,) for c in cases]


def bench(rng):
    # Random bars keep the stack short; a noisy ramp lets it grow long.
    cases = []
    for k in range(10):
        if k % 2:
            cases.append(([min(MAXH, i * MAXH // MAXN + rng.randint(0, 200)) for i in range(MAXN)],))
        else:
            cases.append(([rng.randint(0, MAXH) for _ in range(MAXN)],))
    return cases


@functools.cache
def _largest(heights):
    """Add the bars from high to low and join neighbouring runs; each bar is the lowest of its run."""
    n = len(heights)
    run = [0] * (n + 2)  # length of a run, stored at both of its ends
    best = 0
    for i in sorted(range(n), key=lambda i: -heights[i]):
        left, right = run[i], run[i + 2]
        total = left + 1 + right
        run[i + 1] = run[i + 1 - left] = run[i + 1 + right] = total
        best = max(best, heights[i] * total)
    return best


def reference(heights):
    return _largest(tuple(heights))
