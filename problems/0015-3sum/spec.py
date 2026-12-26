"""15. 3Sum (Medium) - https://leetcode.com/problems/3sum/

Constraints: 3 <= n <= 3000, -1e5 <= nums[i] <= 1e5. Triplets are distinct as multisets,
any order of triplets and within a triplet is accepted.
"""
import functools
from collections import Counter

TITLE = "15. 3Sum"
SIGNATURE = "threeSum(nums: int[]) -> list<list<int>>"

MAXN = 3000
LIM = 10**5


def _rand(rng, n, span):
    return [rng.randint(-span, span) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        ([-1, 0, 1, 2, -1, -4],),
        ([0, 1, 1],),
        ([0, 0, 0],),
        # edge cases
        ([0, 0, 0, 0, 0],),
        ([1, 2, 3],),
        ([-3, -2, -1],),
        ([0, 0, 1],),
        ([-2, 1, 1],),
        ([-2, 1, 1, 1, 1],),
        ([2, -1, -1],),
        ([2, -1, -1, -1, 2],),
        ([-2, 0, 0, 2, 2],),
        ([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6],),
        ([LIM, -LIM, 0],),
        ([LIM, LIM, -LIM],),
        ([-LIM, LIM // 2, LIM // 2],),
        ([0] * MAXN,),
        ([1] * MAXN,),
        (list(range(-60, 61)),),
    ]
    for _ in range(200):
        n = rng.choice([3, 4, rng.randint(5, 20), rng.randint(20, 120)])
        cases.append((_rand(rng, n, rng.choice([1, 3, 10, 100, 1000])),))
    cases.append((_rand(rng, MAXN, LIM),))
    return cases


def bench(rng):
    # Max size: four cases over the full value range (scan dominates), one with a narrower
    # range and thus many triplets (result allocation counts too).
    return [(_rand(rng, MAXN, LIM),) for _ in range(4)] + [(_rand(rng, MAXN, LIM // 10),)]


@functools.cache
def _triplets(nums):
    """Pairs of distinct values plus a count lookup (independent of sort + two pointers)."""
    count = Counter(nums)
    vals = sorted(count)
    out = set()
    for i, a in enumerate(vals):
        for b in vals[i:]:
            c = -a - b
            if c < b:
                break
            if c in count and all(count[x] >= k for x, k in Counter((a, b, c)).items()):
                out.add((a, b, c))
    return out


def check(args, got):
    if not (isinstance(got, list) and all(
            isinstance(t, list) and len(t) == 3 and all(type(x) is int for x in t) for t in got)):
        return "expected a list of triplets"
    want = _triplets(tuple(args[0]))
    have = {tuple(sorted(t)) for t in got}
    if len(have) != len(got):
        return f"{len(got) - len(have)} duplicate triplet(s)"
    if have != want:
        return f"{len(want - have)} triplet(s) missing, {len(have - want)} wrong"
    return True
