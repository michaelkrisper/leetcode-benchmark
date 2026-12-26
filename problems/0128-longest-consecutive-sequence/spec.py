"""128. Longest Consecutive Sequence (Medium) - https://leetcode.com/problems/longest-consecutive-sequence/

Constraints: 0 <= n <= 1e5, -1e9 <= nums[i] <= 1e9.
"""
TITLE = "128. Longest Consecutive Sequence"
SIGNATURE = "longestConsecutive(nums: int[]) -> int"

MAXN = 10**5
LIM = 10**9


def _runs(rng, n, longest):
    """n shuffled numbers made of runs of up to 'longest' consecutive values."""
    nums = []
    while len(nums) < n:
        size = min(rng.randint(1, longest), n - len(nums))
        start = rng.randint(-LIM, LIM - size)
        nums += range(start, start + size)
    rng.shuffle(nums)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [100, 4, 200, 1, 3, 2],
        [0, 3, 7, 2, 5, 8, 4, 6, 0, 1],
        [1, 0, 1, 2],
        # edge cases
        [],
        [5],
        [5, 5, 5],
        [1, 3, 5],
        [2, 1],
        [-1, 0, 1],
        [-LIM, LIM],
        [-LIM, 1 - LIM, LIM, LIM - 1, LIM - 2],
        [0] * MAXN,
        [0] * (MAXN // 2) + list(range(MAXN // 2)),  # many copies of a run's first value
        list(range(MAXN, 0, -1)),
    ]
    for _ in range(250):
        n = rng.randint(1, 200)
        cases.append(rng.choice([
            [rng.randint(-n, n) for _ in range(n)],
            _runs(rng, n, rng.randint(1, 20)),
        ]))
    cases.append(_runs(rng, MAXN, 1000))
    return [(c,) for c in cases]


def bench(rng):
    # Max size: isolated values, short runs, long runs, one single run, dense with duplicates.
    cases = [_runs(rng, MAXN, longest) for longest in (1, 10, 1000)]
    cases.append(rng.sample(range(MAXN), MAXN))
    cases.append([rng.randint(0, MAXN) for _ in range(MAXN)])
    return [(c,) for c in cases]


def reference(nums):
    best = size = 0
    prev = None
    for x in sorted(set(nums)):
        size = size + 1 if x - 1 == prev else 1
        best = max(best, size)
        prev = x
    return best
