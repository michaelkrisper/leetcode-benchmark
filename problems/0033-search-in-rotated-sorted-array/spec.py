"""33. Search in Rotated Sorted Array (Medium) - https://leetcode.com/problems/search-in-rotated-sorted-array/

Constraints: 1 <= n <= 5000, -1e4 <= nums[i], target <= 1e4, distinct values, sorted then rotated.
"""
TITLE = "33. Search in Rotated Sorted Array"
SIGNATURE = "search(nums: int[], target: int) -> int"

MAXN = 5000
LIM = 10**4


def _rotated(rng, n, k=None):
    nums = sorted(rng.sample(range(-LIM, LIM + 1), n))
    k = rng.randrange(n) if k is None else k
    return nums[k:] + nums[:k]


def tests(rng):
    cases = [
        # LeetCode examples
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([4, 5, 6, 7, 0, 1, 2], 3),
        ([1], 0),
        # edge cases
        ([1], 1),
        ([1], 2),
        ([-LIM, LIM], LIM),
        ([LIM, -LIM], LIM),
    ]
    # every rotation, every target in and around the range
    for n in range(1, 9):
        base = [2 * i for i in range(n)]
        cases += [(base[k:] + base[:k], t) for k in range(n) for t in range(-1, 2 * n)]
    for _ in range(100):
        nums = _rotated(rng, rng.randint(1, 300))
        cases.append((nums, rng.choice([rng.choice(nums), rng.randint(-LIM, LIM)])))
    for k in (0, 1, MAXN // 2, MAXN - 1):
        nums = _rotated(rng, MAXN, k)
        cases += [(nums, nums[0]), (nums, nums[-1]), (nums, rng.choice(nums))]
    return cases


def bench(rng):
    # About 12 steps per call, natively well below a microsecond: many cases, half of them hits.
    cases = []
    for k in range(1000):
        nums = _rotated(rng, MAXN)
        cases.append((nums, rng.choice(nums) if k % 2 else rng.randint(-LIM, LIM)))
    return cases


def check(args, got):
    nums, target = args
    want = nums.index(target) if target in nums else -1
    return got == want or f"expected {want}"
