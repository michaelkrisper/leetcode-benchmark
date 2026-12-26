"""75. Sort Colors (Medium) - https://leetcode.com/problems/sort-colors/

Constraints: 1 <= n <= 300, nums[i] is 0, 1 or 2, in place.
"""
import itertools

TITLE = "75. Sort Colors"
SIGNATURE = "sortColors(mut nums: int[]) -> void"

MAXN = 300


def tests(rng):
    cases = [
        # LeetCode examples
        [2, 0, 2, 1, 1, 0],
        [2, 0, 1],
        # edge cases
        [0] * MAXN,
        [1] * MAXN,
        [2] * MAXN,
        [2, 1, 0] * (MAXN // 3),
        [0] * 100 + [1] * 100 + [2] * 100,
        [2] * 100 + [1] * 100 + [0] * 100,
    ]
    cases += [list(p) for n in range(1, 6) for p in itertools.product((0, 1, 2), repeat=n)]
    cases += [rng.choices((0, 1, 2), weights=[rng.random() + 0.01 for _ in range(3)], k=rng.randint(1, MAXN))
              for _ in range(100)]
    return [(c,) for c in cases]


def bench(rng):
    # At most 300 elements per call, so use many cases.
    return [([rng.randint(0, 2) for _ in range(MAXN)],) for _ in range(6000)]


def reference(nums):
    return sorted(nums)
