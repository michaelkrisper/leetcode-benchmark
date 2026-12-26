"""53. Maximum Subarray (Medium) - https://leetcode.com/problems/maximum-subarray/

Constraints: 1 <= n <= 1e5, -1e4 <= nums[i] <= 1e4.
"""
TITLE = "53. Maximum Subarray"
SIGNATURE = "maxSubArray(nums: int[]) -> int"

MAXN = 10**5
LIM = 10**4


def _rand(rng, n, span=LIM):
    return [rng.randint(-span, span) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [-2, 1, -3, 4, -1, 2, 1, -5, 4],
        [1],
        [5, 4, -1, 7, 8],
        # edge cases
        [-1],
        [0],
        [-2, -1],
        [-1, -2],
        [-3, 0, -2],
        [1, -1, 1],
        [2, -1, 2],
        [1, -5, 3],
        [-LIM] * MAXN,
        [LIM] * MAXN,
        [LIM, -LIM] * (MAXN // 2),
    ]
    cases += [_rand(rng, rng.randint(1, 200), rng.choice([1, 5, LIM])) for _ in range(300)]
    cases.append(_rand(rng, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_rand(rng, MAXN),) for _ in range(20)]


def reference(nums):
    """Largest prefix sum minus the smallest earlier one."""
    best = -LIM
    total = lowest = 0
    for x in nums:
        total += x
        best = max(best, total - lowest)
        lowest = min(lowest, total)
    return best
