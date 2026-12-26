"""239. Sliding Window Maximum (Hard) - https://leetcode.com/problems/sliding-window-maximum/

Constraints: 1 <= k <= n <= 1e5, -1e4 <= nums[i] <= 1e4.
"""
from itertools import accumulate

TITLE = "239. Sliding Window Maximum"
SIGNATURE = "maxSlidingWindow(nums: int[], k: int) -> int[]"

MAXN = 10**5
LIM = 10**4


def _rand(rng, n, span=LIM):
    return [rng.randint(-span, span) for _ in range(n)]


def _falling(rng, n):
    """Slowly falling with noise: the queue of candidates gets long."""
    return [LIM - 2 * LIM * i // n + rng.randint(0, 50) - 50 for i in range(1, n + 1)]


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 3, -1, -3, 5, 3, 6, 7], 3),
        ([1], 1),
        # edge cases
        ([1, -1], 1),
        ([9, 11], 2),
        ([4, -2], 2),
        ([7, 7, 7, 7], 2),
        ([1, 2, 3, 4, 5], 3),
        ([5, 4, 3, 2, 1], 3),
        ([5, 4, 3, 2, 1], 5),
        ([LIM] * MAXN, MAXN // 2),
        (_rand(rng, MAXN), 1),
        (_rand(rng, MAXN), MAXN),
        ([max(-LIM, x) for x in _falling(rng, MAXN)], 1000),
    ]
    for _ in range(300):
        n = rng.randint(1, rng.choice([8, 50, 300]))
        cases.append((_rand(rng, n, rng.choice([2, 20, LIM])), rng.randint(1, n)))
    return cases


def bench(rng):
    cases = [(_rand(rng, MAXN), k) for k in (3, 100, 10**4, MAXN // 2) for _ in range(2)]
    cases += [([max(-LIM, x) for x in _falling(rng, MAXN)], k) for k in (100, 10**4)]
    return cases


def reference(nums, k):
    """Every window spans at most two blocks of length k: suffix maximum of one, prefix maximum of the next."""
    left, right = [], []
    for i in range(0, len(nums), k):
        block = nums[i:i + k]
        left += accumulate(block, max)
        right += list(accumulate(reversed(block), max))[::-1]
    return [max(right[i], left[i + k - 1]) for i in range(len(nums) - k + 1)]
