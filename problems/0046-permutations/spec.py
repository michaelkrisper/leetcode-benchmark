"""46. Permutations (Medium) - https://leetcode.com/problems/permutations/

Constraints: 1 <= n <= 6, -10 <= nums[i] <= 10, distinct. Any order is accepted.
"""
import functools
import itertools

TITLE = "46. Permutations"
SIGNATURE = "permute(nums: int[]) -> list<list<int>>"

MAXN = 6


def _nums(rng, n):
    return rng.sample(range(-10, 11), n)


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3],
        [0, 1],
        [1],
        # edge cases
        [-10, 10],
        [0, -1, 1],
        [6, 5, 4, 3, 2, 1],
    ]
    cases += [_nums(rng, n) for n in range(1, MAXN + 1) for _ in range(10)]
    return [(c,) for c in cases]


def bench(rng):
    # 720 permutations each.
    return [(_nums(rng, MAXN),) for _ in range(200)]


@functools.cache
def _all(nums):
    return [list(p) for p in itertools.permutations(sorted(nums))]


def check(args, got):
    want = _all(tuple(args[0]))
    if not (isinstance(got, list) and all(isinstance(p, list) and all(type(x) is int for x in p) for p in got)):
        return "expected a list of int lists"
    return sorted(got) == want or f"expected {len(want)} permutations {want[:3]}..."
