"""169. Majority Element (Easy) - https://leetcode.com/problems/majority-element/

Constraints: 1 <= n <= 5e4, -1e9 <= nums[i] <= 1e9, one value appears more than n / 2 times.
"""
from collections import Counter

TITLE = "169. Majority Element"
SIGNATURE = "majorityElement(nums: int[]) -> int"

MAXN = 5 * 10**4
LIM = 10**9


def _nums(rng, n, span, extra=0):
    """The majority value appears just often enough (plus 'extra' times)."""
    major = rng.randint(-span, span)
    count = min(n, n // 2 + 1 + extra)
    nums = [major] * count + [rng.randint(-span, span) for _ in range(n - count)]
    rng.shuffle(nums)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [3, 2, 3],
        [2, 2, 1, 1, 1, 2, 2],
        # edge cases
        [1],
        [-LIM],
        [5, 5],
        [1, 2, 1],
        [2, 1, 1],
        [1, 1, 2],
        [1, 1, 1, 2, 3],
        [2, 3, 1, 1, 1],
        [1] * (MAXN // 2 + 1) + [2] * (MAXN // 2 - 1),
        [2] * (MAXN // 2 - 1) + [1] * (MAXN // 2 + 1),
    ]
    for _ in range(250):
        cases.append(_nums(rng, rng.randint(1, 200), rng.choice([1, 5, LIM]), rng.choice([0, 0, 5])))
    cases.append(_nums(rng, MAXN, LIM))
    return [(c,) for c in cases]


def bench(rng):
    # Smallest possible majority; values up to 1e4 only, to keep the input file small.
    return [(_nums(rng, MAXN, 10**4),) for _ in range(70)]


def reference(nums):
    return Counter(nums).most_common(1)[0][0]
