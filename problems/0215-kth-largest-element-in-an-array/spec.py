"""215. Kth Largest Element in an Array (Medium) - https://leetcode.com/problems/kth-largest-element-in-an-array/

Constraints: 1 <= k <= n <= 1e5, -1e4 <= nums[i] <= 1e4.
"""
TITLE = "215. Kth Largest Element in an Array"
SIGNATURE = "findKthLargest(nums: int[], k: int) -> int"

MAXN = 10**5
LIM = 10**4


def _nums(rng, n, span=LIM):
    return [rng.randint(-span, span) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        ([3, 2, 1, 5, 6, 4], 2),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4),
        # edge cases
        ([1], 1),
        ([2, 1], 1),
        ([2, 1], 2),
        ([5, 5, 5], 2),
        ([-LIM, LIM], 1),
        # inputs that make a naive quickselect quadratic
        ([7] * MAXN, MAXN // 2),
        ([1, 2] * (MAXN // 2), MAXN // 2),
        (sorted(_nums(rng, MAXN)), 1),
        (sorted(_nums(rng, MAXN)), MAXN),
        (sorted(_nums(rng, MAXN), reverse=True), MAXN // 3),
    ]
    for _ in range(300):
        n = rng.randint(1, 100)
        cases.append((_nums(rng, n, rng.choice([1, 5, LIM])), rng.randint(1, n)))
    cases.append((_nums(rng, MAXN), rng.randint(1, MAXN)))
    return cases


def bench(rng):
    return [(_nums(rng, MAXN), rng.randint(1, MAXN)) for _ in range(12)]


def reference(nums, k):
    return sorted(nums)[-k]
