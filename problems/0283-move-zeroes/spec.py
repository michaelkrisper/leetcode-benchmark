"""283. Move Zeroes (Easy) - https://leetcode.com/problems/move-zeroes/

Constraints: 1 <= n <= 1e4, -2^31 <= nums[i] <= 2^31 - 1, in place, order of the others kept.
"""
TITLE = "283. Move Zeroes"
SIGNATURE = "moveZeroes(mut nums: int[]) -> void"

MAXN = 10**4
LO, HI = -(2**31), 2**31 - 1


def _nums(rng, n, p_zero, span=99):
    return [0 if rng.random() < p_zero else rng.randint(1, span) * rng.choice((1, -1)) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [0, 1, 0, 3, 12],
        [0],
        # edge cases
        [1],
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 2, 3],
        [0, 0, 1],
        [1, 0, 0],
        [LO, 0, HI],
        [0, LO, 0, HI],
        [4, 2, 4, 0, 0, 3, 0, 5, 1, 0],
        [0] * MAXN,
        [1] * MAXN,
        [0] * (MAXN - 1) + [1],
        list(range(1, MAXN)) + [0],
    ]
    for _ in range(300):
        cases.append(_nums(rng, rng.randint(1, rng.choice([8, 50, 300])), rng.random(), rng.choice([9, 10**9])))
    return [(c,) for c in cases]


def bench(rng):
    # Few, half and mostly zeros; every element is looked at once.
    return [(_nums(rng, MAXN, (0.1, 0.5, 0.9)[k % 3]),) for k in range(150)]


def reference(nums):
    rest = [x for x in nums if x != 0]
    return rest + [0] * (len(nums) - len(rest))
