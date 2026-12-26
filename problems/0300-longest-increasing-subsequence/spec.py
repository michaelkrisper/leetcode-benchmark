"""300. Longest Increasing Subsequence (Medium) - https://leetcode.com/problems/longest-increasing-subsequence/

Constraints: 1 <= n <= 2500, -1e4 <= nums[i] <= 1e4, strictly increasing.
"""
TITLE = "300. Longest Increasing Subsequence"
SIGNATURE = "lengthOfLIS(nums: int[]) -> int"

MAXN = 2500
LIM = 10**4


def _rand(rng, n, span=LIM):
    return [rng.randint(-span, span) for _ in range(n)]


def _rising(rng, n, noise):
    """Upward trend with noise: long subsequences."""
    return [max(-LIM, min(LIM, -LIM + 2 * LIM * i // n + rng.randint(-noise, noise))) for i in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [10, 9, 2, 5, 3, 7, 101, 18],
        [0, 1, 0, 3, 2, 3],
        [7, 7, 7, 7, 7, 7, 7],
        # edge cases
        [1],
        [1, 2],
        [2, 1],
        [2, 2],
        [4, 10, 4, 3, 8, 9],
        [1, 3, 6, 7, 9, 4, 10, 5, 6],
        [-LIM, LIM],
        list(range(MAXN)),
        list(range(MAXN, 0, -1)),
        [5] * MAXN,
    ]
    for _ in range(300):
        cases.append(_rand(rng, rng.randint(1, rng.choice([8, 50, 300])), rng.choice([3, 50, LIM])))
    cases += [_rand(rng, MAXN), _rising(rng, MAXN, 300)]
    return [(c,) for c in cases]


def bench(rng):
    # Random (about 100 tails) and rising arrays (many more tails, longer binary searches).
    return [(_rising(rng, MAXN, 1000) if k % 2 else _rand(rng, MAXN),) for k in range(150)]


def reference(nums):
    """best[v] = longest subsequence ending with value v, prefix maxima in a Fenwick tree."""
    rank = {x: i for i, x in enumerate(sorted(set(nums)), 1)}
    tree = [0] * (len(rank) + 1)
    longest = 0
    for x in nums:
        i, best = rank[x] - 1, 0
        while i:
            best = max(best, tree[i])
            i &= i - 1
        best += 1
        longest = max(longest, best)
        i = rank[x]
        while i < len(tree):
            tree[i] = max(tree[i], best)
            i += i & -i
    return longest
