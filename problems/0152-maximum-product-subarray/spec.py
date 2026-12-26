"""152. Maximum Product Subarray (Medium) - https://leetcode.com/problems/maximum-product-subarray/

Constraints: 1 <= n <= 2e4, -10 <= nums[i] <= 10, the product of any subarray fits in an int32.
"""
TITLE = "152. Maximum Product Subarray"
SIGNATURE = "maxProduct(nums: int[]) -> int"

MAXN = 2 * 10**4
INT_MAX = 2**31 - 1


def _nums(rng, n, p_zero, p_one):
    """Between two zeros the absolute product stays below 2^31."""
    nums, product = [], 1
    for _ in range(n):
        if rng.random() < p_zero:
            x = 0
        elif rng.random() < p_one:
            x = rng.choice((1, -1))
        else:
            x = rng.choice((1, -1)) * rng.randint(2, 10)
        if product * abs(x) > INT_MAX:
            x = rng.choice((0, 1, -1))
        product = product * abs(x) or 1
        nums.append(x)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [2, 3, -2, 4],
        [-2, 0, -1],
        # edge cases
        [0],
        [-2],
        [5],
        [0, 2],
        [-2, 3, -4],
        [-1, -2, -3],
        [-2, -3, 0, -5],
        [2, -5, -2, -4, 3],
        [-3, 0, 1, -2],
        [0, 0, 0],
        [10] * 9,
        [-10] * 9,
        [1] * MAXN,
        [-1] * (MAXN - 1),
    ]
    for _ in range(300):
        cases.append(_nums(rng, rng.randint(1, 100), rng.uniform(0, 0.3), rng.uniform(0, 1)))
    cases.append(_nums(rng, MAXN, 0.01, 0.9))
    return [(c,) for c in cases]


def bench(rng):
    return [(_nums(rng, MAXN, (0.0, 0.05, 0.2)[k % 3], 0.8),) for k in range(90)]


def reference(nums):
    """The best product of a zero-free block is one of its prefix or suffix products."""
    best = nums[0]
    for seq in (nums, reversed(nums)):
        product = 1
        for x in seq:
            product *= x
            best = max(best, product)
            product = product or 1
    return best
