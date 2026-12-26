"""1. Two Sum (Easy) - https://leetcode.com/problems/two-sum/

Constraints: 2 <= n <= 1e4, -1e9 <= nums[i], target <= 1e9, exactly one valid answer.
"""
TITLE = "1. Two Sum"
SIGNATURE = "twoSum(nums: int[], target: int) -> int[]"

LIM = 10**9


def _unique_pairs(nums, target):
    seen, count = {}, 0
    for x in nums:
        count += seen.get(target - x, 0)
        seen[x] = seen.get(x, 0) + 1
    return count


def _gen(rng, n, lo, hi, j=None):
    while True:
        nums = [rng.randint(lo, hi) for _ in range(n)]
        jj = n - 1 if j is None else j
        i = rng.randrange(jj)
        target = nums[i] + nums[jj]
        if -LIM <= target <= LIM and _unique_pairs(nums, target) == 1:
            return (nums, target)


def tests(rng):
    cases = [
        # LeetCode examples
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
        # edge cases
        ([0, 4, 3, 0], 0),
        ([-1, -2, -3, -4, -5], -8),
        ([-3, 4, 3, 90], 0),
        ([10**9, -(10**9)], 0),
        ([10**9, 7, -1], 10**9 - 1),
        ([-(10**9), 2, 10**9 - 2], 10**9),
        ([1, 20, 30, 40, 9], 10),
        ([2, 5, 5, 11], 10),
    ]
    for _ in range(200):
        n = rng.choice([2, 3, rng.randint(4, 20), rng.randint(20, 300)])
        span = max(rng.choice([10, 1000, LIM]), 2 * n * n)  # sparse enough for a unique answer
        cases.append(_gen(rng, n, -span, span, j=rng.randrange(1, n)))
    cases.append(_gen(rng, 10**4, -LIM // 2, LIM // 2))
    return cases


def bench(rng):
    # 100 max-size cases; answer's second index is last, so a one-pass scan sees all n elements.
    return [_gen(rng, 10**4, -LIM // 2, LIM // 2) for _ in range(100)]


def check(args, got):
    nums, target = args
    if not (isinstance(got, list) and len(got) == 2 and all(type(x) is int for x in got)):
        return "expected two indices"
    i, j = got
    if i == j or not (0 <= i < len(nums) and 0 <= j < len(nums)):
        return "invalid indices"
    if nums[i] + nums[j] != target:
        return f"nums[{i}] + nums[{j}] != {target}"
    return True
