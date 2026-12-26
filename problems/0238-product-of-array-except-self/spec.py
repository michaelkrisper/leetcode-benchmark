"""238. Product of Array Except Self (Medium) - https://leetcode.com/problems/product-of-array-except-self/

Constraints: 2 <= n <= 1e5, -30 <= nums[i] <= 30, every prefix and suffix product fits an int32.
"""
import math

TITLE = "238. Product of Array Except Self"
SIGNATURE = "productExceptSelf(nums: int[]) -> int[]"

MAXN = 10**5
LIMIT = 2**31 - 1


def _nums(rng, n, zeros=0):
    """Mostly +-1; larger factors as long as the total product fits, then some zeros."""
    nums = [rng.choice((1, 1, -1)) for _ in range(n)]
    product = 1
    for i in rng.sample(range(n), min(n, 30)):
        x = rng.randint(2, 30)
        if product * x <= LIMIT:
            product *= x
            nums[i] *= x
    for i in rng.sample(range(n), min(n, zeros)):
        nums[i] = 0
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3, 4],
        [-1, 1, 0, -3, 3],
        # edge cases
        [0, 0],
        [0, 5],
        [5, 0],
        [7, -9],
        [30, 30, 30, 30, 30, 30],
        [-30, 30, -30, 30, -30, 30],
        [2, 0, 3, 0, 4],
        [-1, -1, -1],
        [1] * MAXN,
        [0] * MAXN,
        _nums(rng, MAXN),
        _nums(rng, MAXN, 1),
    ]
    for _ in range(300):
        cases.append(_nums(rng, rng.randint(2, rng.choice([6, 40, 300])), rng.choice([0, 0, 1, 2])))
    return [(c,) for c in cases]


def bench(rng):
    return [(_nums(rng, MAXN, k % 3),) for k in range(12)]


def reference(nums):
    """Division by the element, with zeros counted separately."""
    zeros = nums.count(0)
    product = math.prod(x for x in nums if x)
    if zeros > 1:
        return [0] * len(nums)
    if zeros == 1:
        return [0 if x else product for x in nums]
    return [product // x for x in nums]
