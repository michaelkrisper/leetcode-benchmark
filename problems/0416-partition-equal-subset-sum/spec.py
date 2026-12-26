"""416. Partition Equal Subset Sum (Medium) - https://leetcode.com/problems/partition-equal-subset-sum/

Constraints: 1 <= n <= 200, 1 <= nums[i] <= 100.
"""
TITLE = "416. Partition Equal Subset Sum"
SIGNATURE = "canPartition(nums: int[]) -> bool"

MAXN = 200
MAXV = 100


def _even(rng, nums):
    """Make the sum even, otherwise the answer is trivial."""
    if sum(nums) % 2:
        nums[0] += 1 if nums[0] < MAXV else -1
    return nums


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 5, 11, 5],
        [1, 2, 3, 5],
        # edge cases
        [1],
        [2],
        [1, 1],
        [1, 2],
        [2, 2, 1, 1],
        [1, 1, 100],
        [3, 3, 3, 4, 5],
        [1, 2, 5],
        [2, 2, 3, 5],
        [100, 100, 98],
        [MAXV] * MAXN,
        [MAXV] * (MAXN - 1),
        [MAXV] * (MAXN - 1) + [98],
        [1] * (MAXN - 2) + [MAXV, MAXV],
    ]
    for _ in range(300):
        nums = [rng.randint(1, rng.choice([5, 30, MAXV])) for _ in range(rng.randint(1, rng.choice([5, 12, 40])))]
        cases.append(_even(rng, nums) if rng.random() < 0.8 else nums)
    return [(c,) for c in cases]


def bench(rng):
    # Max length and even sum; the table is always filled completely (about 200 x 5000 to 200 x 7500 steps).
    cases = [_even(rng, [rng.randint(lo, MAXV) for _ in range(MAXN)]) for lo in (1, 1, 50)]
    cases.append([MAXV] * (MAXN - 1) + [98])  # not possible
    return [(c,) for c in cases]


def reference(nums):
    """All subset sums as the bits of an integer."""
    total = sum(nums)
    sums = 1
    for x in nums:
        sums |= sums << x
    return total % 2 == 0 and bool(sums >> (total // 2) & 1)
