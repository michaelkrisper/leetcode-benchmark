"""189. Rotate Array (Medium) - https://leetcode.com/problems/rotate-array/

Constraints: 1 <= n <= 1e5, -2^31 <= nums[i] <= 2^31 - 1, 0 <= k <= 1e5.
"""
TITLE = "189. Rotate Array"
SIGNATURE = "rotate(mut nums: int[], k: int) -> void"

MAXN = 10**5
MAXK = 10**5
LO, HI = -(2**31), 2**31 - 1


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 2, 3, 4, 5, 6, 7], 3),
        ([-1, -100, 3, 99], 2),
        # edge cases
        ([1], 0),
        ([1], 1),
        ([1], MAXK),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2], 3),
        ([LO, HI, 0], 1),
        ([1, 2, 3], 0),
        (list(range(MAXN)), 1),
        (list(range(MAXN)), MAXN - 1),
        (list(range(MAXN)), MAXN),
    ]
    cases += [(list(range(n)), k) for n in range(1, 9) for k in range(2 * n + 2)]
    for _ in range(150):
        n = rng.randint(1, 200)
        cases.append(([rng.randint(LO, HI) for _ in range(n)], rng.choice([rng.randint(0, n), rng.randint(0, MAXK)])))
    return cases


def bench(rng):
    # Max size; values up to 1e4 only, to keep the input file small.
    return [([rng.randint(-(10**4), 10**4) for _ in range(MAXN)], rng.randint(1, MAXK - 1)) for _ in range(35)]


def reference(nums, k):
    k %= len(nums)
    return nums[len(nums) - k:] + nums[:len(nums) - k]
