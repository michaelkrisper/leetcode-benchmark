"""55. Jump Game (Medium) - https://leetcode.com/problems/jump-game/

Constraints: 1 <= n <= 1e4, 0 <= nums[i] <= 1e5.
"""
TITLE = "55. Jump Game"
SIGNATURE = "canJump(nums: int[]) -> bool"

MAXN = 10**4
MAXV = 10**5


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


def _blocked(nums, p):
    """Nothing gets past index p."""
    return [min(x, p - i) for i, x in enumerate(nums[:p + 1])] + nums[p + 1:]


def tests(rng):
    cases = [
        # LeetCode examples
        [2, 3, 1, 1, 4],
        [3, 2, 1, 0, 4],
        # edge cases
        [0],
        [5],
        [0, 1],
        [1, 0],
        [1, 0, 0],
        [2, 0, 0],
        [1, 1, 1, 0],
        [0, 0],
        [2, 5, 0, 0],
        [MAXV, 0, 0, 0],
        [1] * MAXN,
        [MAXV] * MAXN,
        [1] * (MAXN - 2) + [0, 1],
    ]
    for _ in range(300):
        nums = _reachable(rng, rng.randint(1, 200), rng.choice([1, 2, 5, 50, MAXV]))
        cases.append(_blocked(nums, rng.randrange(len(nums))) if rng.random() < 0.5 else nums)
    return [(c,) for c in cases]


def bench(rng):
    # The end is reachable or blocked only in the last 1 %, so (almost) all elements are scanned;
    # small values rule out shortcuts.
    cases = []
    for k in range(200):
        nums = _reachable(rng, MAXN, (3, 10, 30)[k % 3])
        cases.append((_blocked(nums, rng.randrange(MAXN - MAXN // 100, MAXN - 1)) if k % 2 else nums,))
    return cases


def reference(nums):
    """Backwards: leftmost index known to reach the end."""
    goal = len(nums) - 1
    for i in range(len(nums) - 2, -1, -1):
        if i + nums[i] >= goal:
            goal = i
    return goal == 0
