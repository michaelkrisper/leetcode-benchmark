"""31. Next Permutation (Medium) - https://leetcode.com/problems/next-permutation/

Constraints: 1 <= n <= 100, 0 <= nums[i] <= 100.
"""
import itertools

TITLE = "31. Next Permutation"
SIGNATURE = "nextPermutation(mut nums: int[]) -> void"

MAXN = 100


def _long_suffix(rng, n, tail):
    """Random array whose last 'tail' elements are non-increasing."""
    nums = [rng.randint(0, 100) for _ in range(n)]
    return nums[:n - tail] + sorted(nums[n - tail:], reverse=True)


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3],
        [3, 2, 1],
        [1, 1, 5],
        # edge cases
        [1],
        [1, 2],
        [2, 1],
        [2, 2],
        [1, 3, 2],
        [2, 3, 1],
        [1, 5, 1],
        [2, 3, 3, 1],
        [5, 4, 7, 5, 3, 2],
        [0] * MAXN,
        list(range(MAXN)),
        list(range(MAXN, 0, -1)),
        [0] + [100] * (MAXN - 1),
    ]
    cases += [list(p) for p in itertools.permutations([1, 2, 3, 4])]
    cases += [list(p) for p in sorted(set(itertools.permutations([1, 1, 2, 2, 3])))]
    for _ in range(200):
        n = rng.randint(1, MAXN)
        top = rng.choice([1, 3, 100])
        nums = [rng.randint(0, top) for _ in range(n)]
        cases.append(rng.choice([nums, _long_suffix(rng, n, rng.randint(1, n))]))
    return [(c,) for c in cases]


def bench(rng):
    # Random arrays stop after a few steps; long non-increasing suffixes force the full scan.
    return [(_long_suffix(rng, MAXN, rng.randint(MAXN // 2, MAXN)),) for _ in range(20000)]


def reference(nums):
    """Raise the last element that has something larger behind it as little as possible, sort the rest."""
    biggest = -1
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] < biggest:
            rest = sorted(nums[i:])
            up = min(x for x in rest if x > nums[i])
            rest.remove(up)
            return nums[:i] + [up] + rest
        biggest = max(biggest, nums[i])
    return sorted(nums)
