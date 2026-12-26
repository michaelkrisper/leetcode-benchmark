"""198. House Robber (Medium) - https://leetcode.com/problems/house-robber/

Constraints: 1 <= n <= 100, 0 <= nums[i] <= 400.
"""
TITLE = "198. House Robber"
SIGNATURE = "rob(nums: int[]) -> int"

MAXN = 100
MAXV = 400


def _nums(rng, n, top=MAXV):
    return [rng.randint(0, top) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3, 1],
        [2, 7, 9, 3, 1],
        # edge cases
        [0],
        [5],
        [1, 2],
        [2, 1],
        [2, 1, 1, 2],
        [1, 3, 1],
        [2, 3, 2],
        [0, 0, 0],
        [MAXV] * MAXN,
        [0, MAXV] * (MAXN // 2),
    ]
    cases += [_nums(rng, rng.randint(1, MAXN), rng.choice([1, 10, MAXV])) for _ in range(300)]
    return [(c,) for c in cases]


def bench(rng):
    # At most 100 houses, so use many cases.
    return [(_nums(rng, MAXN),) for _ in range(20000)]


def reference(nums):
    """best[i]: house i is robbed, the previous one was two or three houses back."""
    best = [0, 0, 0]
    for x in nums:
        best.append(x + max(best[-2], best[-3]))
    return max(best[-2:])
