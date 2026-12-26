"""560. Subarray Sum Equals K (Medium) - https://leetcode.com/problems/subarray-sum-equals-k/

Constraints: 1 <= n <= 2e4, -1000 <= nums[i] <= 1000, -1e7 <= k <= 1e7.
"""
from bisect import bisect_left
from itertools import accumulate

TITLE = "560. Subarray Sum Equals K"
SIGNATURE = "subarraySum(nums: int[], k: int) -> int"

MAXN = 2 * 10**4
MAXV = 1000
MAXK = 10**7


def _rand(rng, n, span=MAXV):
    return [rng.randint(-span, span) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 1, 1], 2),
        ([1, 2, 3], 3),
        # edge cases
        ([1], 0),
        ([1], 1),
        ([0], 0),
        ([0, 0, 0], 0),
        ([-1, -1, 1], 0),
        ([1, -1, 0], 0),
        ([3, 4, 7, 2, -3, 1, 4, 2], 7),
        ([-5], -5),
        ([MAXV] * 10**4, MAXK),
        ([-MAXV] * 10**4, -MAXK),
        ([0] * MAXN, 0),  # largest possible result
        ([1] * MAXN, MAXN),
        ([1, -1] * (MAXN // 2), 0),
        ([1] * MAXN, -1),
    ]
    for _ in range(300):
        span = rng.choice([1, 5, 50, MAXV])
        cases.append((_rand(rng, rng.randint(1, rng.choice([8, 50, 300])), span), rng.randint(-2 * span, 2 * span)))
    return cases


def bench(rng):
    # Wide values: almost every prefix sum is new; narrow values: few keys with high counts.
    return [(_rand(rng, MAXN, (MAXV, 5)[k % 2]), rng.randint(-20, 20)) for k in range(60)]


def reference(nums, k):
    """For every end the starts to its left, by binary search in the positions of the matching prefix sum."""
    prefix = [0, *accumulate(nums)]
    positions = {}
    for i, s in enumerate(prefix):
        positions.setdefault(s, []).append(i)
    return sum(bisect_left(positions[s - k], i) for i, s in enumerate(prefix) if s - k in positions)
