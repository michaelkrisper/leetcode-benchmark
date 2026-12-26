"""78. Subsets (Medium) - https://leetcode.com/problems/subsets/

Constraints: 1 <= n <= 10, -10 <= nums[i] <= 10, distinct. Any order of subsets and within a subset
is accepted.
"""
import functools
import itertools

TITLE = "78. Subsets"
SIGNATURE = "subsets(nums: int[]) -> list<list<int>>"

MAXN = 10


def _nums(rng, n):
    return rng.sample(range(-10, 11), n)


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3],
        [0],
        # edge cases
        [-10, 10],
        [3, 1, 2],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    ]
    cases += [_nums(rng, n) for n in range(1, MAXN + 1) for _ in range(10)]
    return [(c,) for c in cases]


def bench(rng):
    # 1024 subsets each.
    return [(_nums(rng, MAXN),) for _ in range(300)]


@functools.cache
def _all(nums):
    return sorted(c for k in range(len(nums) + 1) for c in itertools.combinations(sorted(nums), k))


def check(args, got):
    if not (isinstance(got, list) and all(isinstance(c, list) and all(type(x) is int for x in c) for c in got)):
        return "expected a list of int lists"
    want = _all(tuple(args[0]))
    return sorted(tuple(sorted(c)) for c in got) == want or f"expected {len(want)} distinct subsets"
