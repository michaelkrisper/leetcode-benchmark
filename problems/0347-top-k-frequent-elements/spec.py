"""347. Top K Frequent Elements (Medium) - https://leetcode.com/problems/top-k-frequent-elements/

Constraints: 1 <= n <= 1e5, -1e4 <= nums[i] <= 1e4, 1 <= k <= number of distinct values,
the answer is unique. Any order is accepted.
"""
from collections import Counter
from itertools import groupby

TITLE = "347. Top K Frequent Elements"
SIGNATURE = "topKFrequent(nums: int[], k: int) -> int[]"

MAXN = 10**5
LIM = 10**4


def _case(rng, n, span=LIM, skew=1):
    """Random values (skew > 1: a few are much more frequent) with a k that makes the answer unique."""
    nums = [int((2 * span + 1) * rng.random() ** skew) - span for _ in range(n)]
    freq = sorted(Counter(nums).values(), reverse=True) + [0]
    return (nums, rng.choice([k for k in range(1, len(freq)) if freq[k - 1] != freq[k]]))


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 1, 1, 2, 2, 3], 2),
        ([1], 1),
        ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2),
        # edge cases
        ([-1, -1], 1),
        ([3, 0, 1, 0], 1),
        ([1, 2, 3], 3),
        ([4, 1, -1, 2, -1, 2, 3], 2),
        ([LIM, -LIM, LIM], 1),
        ([0] * MAXN, 1),
        ([i // 5 - LIM for i in range(MAXN)], MAXN // 5),
    ]
    for _ in range(300):
        cases.append(_case(rng, rng.randint(1, rng.choice([8, 50, 500])), rng.choice([2, 20, LIM]), rng.choice([1, 3])))
    cases.append(_case(rng, MAXN, LIM, 3))
    return cases


def bench(rng):
    # Max length, skewed: some very frequent values and thousands of rare ones.
    return [_case(rng, MAXN, LIM, 2 + k % 3) for k in range(9)]


def check(args, got):
    nums, k = args
    groups = sorted(((len(list(g)), x) for x, g in groupby(sorted(nums))), reverse=True)
    want = sorted(x for _, x in groups[:k])
    if not (isinstance(got, list) and all(type(x) is int for x in got)):
        return "expected a list of ints"
    return sorted(got) == want or f"expected {len(want)} values {want[:5]}..."
