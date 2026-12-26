"""287. Find the Duplicate Number (Medium) - https://leetcode.com/problems/find-the-duplicate-number/

Constraints: 1 <= n <= 1e5, nums has n + 1 elements in 1..n, exactly one value is repeated (twice or more).
"""
from collections import Counter

TITLE = "287. Find the Duplicate Number"
SIGNATURE = "findDuplicate(nums: int[]) -> int"

MAXN = 10**5


def _nums(rng, n, times=2):
    """n + 1 shuffled values in 1..n, one of them 'times' times."""
    vals = rng.sample(range(1, n + 1), n + 2 - times)
    nums = vals + [vals[0]] * (times - 1)
    rng.shuffle(nums)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 3, 4, 2, 2],
        [3, 1, 3, 4, 2],
        [3, 3, 3, 3, 3],
        # edge cases
        [1, 1],
        [1, 1, 2],
        [2, 1, 2],
        [2, 2, 2],
        [1, 2, 3, 4, 4],
        [4, 3, 1, 4, 2],
        [2, 5, 9, 6, 9, 3, 8, 9, 7, 1],
        [1] * (MAXN + 1),
        list(range(1, MAXN + 1)) + [MAXN],
        list(range(1, MAXN + 1)) + [1],
        _nums(rng, MAXN),
        _nums(rng, MAXN, MAXN // 2),
    ]
    for _ in range(300):
        n = rng.randint(1, rng.choice([5, 30, 300]))
        cases.append(_nums(rng, n, rng.choice([2, rng.randint(2, n + 1)])))
    return [(c,) for c in cases]


def bench(rng):
    # A single extra element gives the longest cycles; the walk length still varies a lot per case.
    return [(_nums(rng, MAXN),) for _ in range(12)]


def reference(nums):
    return Counter(nums).most_common(1)[0][0]
