"""45. Jump Game II (Medium) - https://leetcode.com/problems/jump-game-ii/

Constraints: 1 <= n <= 1e4, 0 <= nums[i] <= 1000, the last index is always reachable.
"""
TITLE = "45. Jump Game II"
SIGNATURE = "jump(nums: int[]) -> int"

MAXN = 10**4
MAXV = 1000


def _reachable(rng, n, top):
    """Random values in 0..top; a zero that would block the way becomes a positive value."""
    nums, reach = [], 0
    for i in range(n):
        x = rng.randint(0, top)
        if x == 0 and reach <= i:
            x = rng.randint(1, top)
        nums.append(x)
        reach = max(reach, i + x)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [2, 3, 1, 1, 4],
        [2, 3, 0, 1, 4],
        # edge cases
        [0],
        [5],
        [1, 0],
        [1, 1],
        [2, 0, 0],
        [1, 2, 3],
        [1, 1, 1, 1],
        [3, 2, 1, 0],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 0],
        [1] * MAXN,
        [MAXV] * MAXN,
        [MAXV] + [0] * MAXV,
    ]
    for _ in range(300):
        cases.append(_reachable(rng, rng.randint(1, 200), rng.choice([1, 2, 5, 50, MAXV])))
    return [(c,) for c in cases]


def bench(rng):
    # One pass over all n elements, whatever the values are.
    return [(_reachable(rng, MAXN, (3, 30, MAXV)[k % 3]),) for k in range(200)]


def reference(nums):
    """steps[i] = steps[j] + 1 for the first j that reaches i (steps never decreases)."""
    steps, j = [0], 0
    for i in range(1, len(nums)):
        while j + nums[j] < i:
            j += 1
        steps.append(steps[j] + 1)
    return steps[-1]
