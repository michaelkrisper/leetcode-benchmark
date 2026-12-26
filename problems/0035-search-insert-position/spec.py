"""35. Search Insert Position (Easy) - https://leetcode.com/problems/search-insert-position/

Constraints: 1 <= n <= 1e4, -1e4 <= nums[i], target <= 1e4, distinct values sorted ascending.
"""
import bisect

TITLE = "35. Search Insert Position"
SIGNATURE = "searchInsert(nums: int[], target: int) -> int"

MAXN = 10**4
LIM = 10**4


def _sorted(rng, n):
    return sorted(rng.sample(range(-LIM, LIM + 1), n))


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 3, 5, 6], 5),
        ([1, 3, 5, 6], 2),
        ([1, 3, 5, 6], 7),
        # edge cases
        ([1, 3, 5, 6], 0),
        ([0], 0),
        ([0], 1),
        ([0], -1),
        ([-LIM, LIM], -LIM),
        ([-LIM, LIM], LIM),
        ([-LIM, LIM], 0),
    ]
    for n in range(1, 10):
        cases += [([2 * i for i in range(n)], t) for t in range(-1, 2 * n)]
    for _ in range(150):
        cases.append((_sorted(rng, rng.randint(1, 300)), rng.randint(-LIM, LIM)))
    nums = _sorted(rng, MAXN)
    cases += [(nums, t) for t in (nums[0], nums[-1], -LIM, LIM, 0)]
    return cases


def bench(rng):
    # About 14 steps per call, natively well below a microsecond: many cases.
    return [(_sorted(rng, MAXN), rng.randint(-LIM, LIM)) for _ in range(500)]


def check(args, got):
    want = bisect.bisect_left(*args)
    return got == want or f"expected {want}"
