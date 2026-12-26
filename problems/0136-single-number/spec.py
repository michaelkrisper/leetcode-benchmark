"""136. Single Number (Easy) - https://leetcode.com/problems/single-number/

Constraints: 1 <= n <= 3e4, -3e4 <= nums[i] <= 3e4, every value appears twice except for one.
"""
from collections import Counter

TITLE = "136. Single Number"
SIGNATURE = "singleNumber(nums: int[]) -> int"

MAXN = 3 * 10**4 - 1  # n is always odd
LIM = 3 * 10**4


def _nums(rng, n, span=LIM):
    vals = rng.sample(range(-span, span + 1), n // 2 + 1)
    nums = vals + vals[1:]
    rng.shuffle(nums)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [2, 2, 1],
        [4, 1, 2, 1, 2],
        [1],
        # edge cases
        [0],
        [-LIM],
        [0, 1, 1],
        [-1, 1, -1],
        [-1, -1, 0],
        [LIM, -LIM, LIM],
    ]
    cases += [_nums(rng, 2 * rng.randint(0, 100) + 1, rng.choice([101, LIM])) for _ in range(200)]
    cases.append(_nums(rng, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_nums(rng, MAXN),) for _ in range(120)]


def reference(nums):
    return next(x for x, k in Counter(nums).items() if k == 1)
