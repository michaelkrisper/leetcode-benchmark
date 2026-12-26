"""41. First Missing Positive (Hard) - https://leetcode.com/problems/first-missing-positive/

Constraints: 1 <= n <= 1e5, -2^31 <= nums[i] <= 2^31 - 1.
"""
TITLE = "41. First Missing Positive"
SIGNATURE = "firstMissingPositive(nums: int[]) -> int"

MAXN = 10**5
LO, HI = -(2**31), 2**31 - 1


def _shuffled(rng, nums):
    nums = list(nums)
    rng.shuffle(nums)
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 0],
        [3, 4, -1, 1],
        [7, 8, 9, 11, 12],
        # edge cases
        [1],
        [2],
        [0],
        [-5],
        [1, 1],
        [2, 2],
        [1, 1, 2, 2],
        [2, 1],
        [LO, HI],
        [HI, 1, LO, 2],
        [3, 3, 3, 3],
        list(range(1, MAXN + 1)),
        list(range(MAXN, 0, -1)),
        _shuffled(rng, range(2, MAXN + 2)),
        [1] * MAXN,
    ]
    for _ in range(300):
        n = rng.randint(1, 60)
        cases.append(rng.choice([
            [rng.randint(-3, n + 3) for _ in range(n)],
            _shuffled(rng, range(1, n + 1)),
            _shuffled(rng, [x if rng.random() < 0.95 else rng.randint(LO, HI) for x in range(1, n + 1)]),
        ]))
    return [(c,) for c in cases]


def bench(rng):
    # Max size: full permutations (every element has to move) and arrays with noise.
    cases = [_shuffled(rng, range(1, MAXN + 1)) for _ in range(5)]
    cases += [_shuffled(rng, [x if rng.random() < 0.7 else rng.randint(LO, HI) for x in range(1, MAXN + 1)])
              for _ in range(5)]
    return [(c,) for c in cases]


def reference(nums):
    present = set(nums)
    k = 1
    while k in present:
        k += 1
    return k
