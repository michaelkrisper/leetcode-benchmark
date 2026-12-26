"""34. Find First and Last Position of Element in Sorted Array (Medium) - https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Constraints: 0 <= n <= 1e5, -1e9 <= nums[i], target <= 1e9, sorted ascending.
"""
import bisect

TITLE = "34. Find First and Last Position of Element in Sorted Array"
SIGNATURE = "searchRange(nums: int[], target: int) -> int[]"

MAXN = 10**5
LIM = 10**9


def _sorted(rng, n, lo, hi):
    return sorted(rng.randint(lo, hi) for _ in range(n))


def tests(rng):
    cases = [
        # LeetCode examples
        ([5, 7, 7, 8, 8, 10], 8),
        ([5, 7, 7, 8, 8, 10], 6),
        ([], 0),
        # edge cases
        ([1], 1),
        ([1], 0),
        ([1], 2),
        ([2, 2], 2),
        ([1, 2, 2], 2),
        ([1, 1, 2], 1),
        ([-LIM, LIM], LIM),
        ([-LIM, LIM], -LIM),
        ([LIM] * 5, LIM),
        ([7] * MAXN, 7),
        ([7] * MAXN, 8),
    ]
    for _ in range(300):
        top = rng.choice([1, 5, 30, LIM])
        nums = _sorted(rng, rng.randint(0, 100), -top, top)
        cases.append((nums, rng.choice(nums) if nums and rng.random() < 0.7 else rng.randint(-top, top)))
    nums = _sorted(rng, MAXN, -LIM, LIM)
    cases += [(nums, nums[0]), (nums, nums[-1]), (nums, nums[MAXN // 3]), (nums, 0)]
    return cases


def bench(rng):
    # Two binary searches per call. n = 1e4 instead of 1e5 costs 3 steps less each but keeps the
    # input file small enough for many cases.
    n = 10**4
    cases = []
    for k in range(500):
        nums = _sorted(rng, n, 0, n // rng.choice([1, 10, 100]))
        cases.append((nums, rng.choice(nums) if k % 5 else rng.randint(0, n)))
    return cases


def check(args, got):
    nums, target = args
    lo, hi = bisect.bisect_left(nums, target), bisect.bisect_right(nums, target)
    want = [lo, hi - 1] if lo < hi else [-1, -1]
    return got == want or f"expected {want}"
