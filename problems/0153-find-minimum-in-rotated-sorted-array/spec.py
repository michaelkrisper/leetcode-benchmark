"""153. Find Minimum in Rotated Sorted Array (Medium) - https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Constraints: 1 <= n <= 5000, -5000 <= nums[i] <= 5000, distinct values, sorted then rotated.
"""
TITLE = "153. Find Minimum in Rotated Sorted Array"
SIGNATURE = "findMin(nums: int[]) -> int"

MAXN = 5000
LIM = 5000


def _rotated(rng, n, k=None):
    nums = sorted(rng.sample(range(-LIM, LIM + 1), n))
    k = rng.randrange(n) if k is None else k
    return nums[k:] + nums[:k]


def tests(rng):
    cases = [
        # LeetCode examples
        [3, 4, 5, 1, 2],
        [4, 5, 6, 7, 0, 1, 2],
        [11, 13, 15, 17],
        # edge cases
        [1],
        [1, 2],
        [2, 1],
        [LIM, -LIM],
    ]
    # every rotation of small arrays
    cases += [_rotated(rng, n, k) for n in range(1, 12) for k in range(n)]
    cases += [_rotated(rng, rng.randint(1, 300)) for _ in range(150)]
    cases += [_rotated(rng, MAXN, k) for k in (0, 1, MAXN // 2, MAXN - 1)]
    return [(c,) for c in cases]


def bench(rng):
    # About 12 steps per call, natively well below a microsecond: many cases.
    return [(_rotated(rng, MAXN),) for _ in range(800)]


def check(args, got):
    want = min(args[0])
    return got == want or f"expected {want}"
