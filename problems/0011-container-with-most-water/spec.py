"""11. Container With Most Water (Medium) - https://leetcode.com/problems/container-with-most-water/

Constraints: 2 <= n <= 1e5, 0 <= height[i] <= 1e4.
"""
import functools

TITLE = "11. Container With Most Water"
SIGNATURE = "maxArea(height: int[]) -> int"

MAXN = 10**5
MAXH = 10**4


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 8, 6, 2, 5, 4, 8, 3, 7],),
        ([1, 1],),
        # edge cases
        ([0, 0],),
        ([0, 5],),
        ([MAXH, MAXH],),
        ([4, 3, 2, 1, 4],),
        ([1, 2, 1],),
        ([1, 2, 4, 3],),
        ([0, 0, 7, 0, 7, 0, 0],),
        ([1, 1000, 1000, 1],),
        (list(range(1, 200)),),
        (list(range(200, 0, -1)),),
        ([MAXH] * MAXN,),
        ([0] * MAXN,),
        ([1] + [0] * (MAXN - 2) + [1],),
    ]
    for _ in range(200):
        n = rng.choice([2, 3, rng.randint(4, 20), rng.randint(20, 300)])
        top = rng.choice([1, 10, 1000, MAXH])
        cases.append(([rng.randint(0, top) for _ in range(n)],))
    cases.append(([rng.randint(0, MAXH) for _ in range(MAXN)],))
    return cases


def bench(rng):
    # Two pointers always take n - 1 steps; random heights make the branch unpredictable.
    return [([rng.randint(0, MAXH) for _ in range(MAXN)],) for _ in range(20)]


@functools.cache
def _best(height):
    """Each line as the shorter side, paired with the farthest line at least as high."""
    order = sorted(range(len(height)), key=lambda i: -height[i])
    lo = hi = order[0]
    best = 0
    for i in order[1:]:
        best = max(best, height[i] * max(i - lo, hi - i))
        lo, hi = min(lo, i), max(hi, i)
    return best


def reference(height):
    return _best(tuple(height))
