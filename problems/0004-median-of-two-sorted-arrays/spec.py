"""4. Median of Two Sorted Arrays (Hard) - https://leetcode.com/problems/median-of-two-sorted-arrays/

Constraints: 0 <= m, n <= 1000, 1 <= m + n <= 2000, -1e6 <= nums1[i], nums2[i] <= 1e6,
both sorted ascending. Required complexity O(log(m+n)).
"""
TITLE = "4. Median of Two Sorted Arrays"
SIGNATURE = "findMedianSortedArrays(nums1: int[], nums2: int[]) -> double"

LIM = 10**6
MAXN = 1000
MODES = ("same", "shifted", "nested", "disjoint", "dups")


def _arr(rng, k, lo, hi):
    return sorted(rng.randint(lo, hi) for _ in range(k))


def _gen(rng, m, n, mode):
    """Two sorted arrays of sizes m, n whose value ranges relate according to mode."""
    if mode == "same":  # fully interleaved
        a, b = _arr(rng, m, -LIM, LIM), _arr(rng, n, -LIM, LIM)
    elif mode == "shifted":  # partial overlap
        s = rng.randint(1, LIM)
        a, b = _arr(rng, m, -LIM, LIM - s), _arr(rng, n, -LIM + s, LIM)
    elif mode == "nested":  # one range inside the other
        w = rng.randint(0, LIM)
        a, b = _arr(rng, m, -w, w), _arr(rng, n, -LIM, LIM)
    elif mode == "disjoint":  # every element of a below every element of b
        c = rng.randint(-LIM + 1, LIM)
        a, b = _arr(rng, m, -LIM, c - 1), _arr(rng, n, c, LIM)
    else:  # few distinct values, many duplicates across both arrays
        w = rng.choice([0, 1, 3, 10])
        a, b = _arr(rng, m, -w, w), _arr(rng, n, -w, w)
    return (a, b) if rng.random() < 0.5 else (b, a)


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 3], [2]),
        ([1, 2], [3, 4]),
        # one side empty
        ([], [1]),
        ([2], []),
        ([], [2, 3]),
        ([], [1, 2, 3, 4]),
        ([1, 2, 3, 4, 5], []),
        # single elements
        ([1], [1]),
        ([1], [2]),
        ([2], [1]),
        ([1], [2, 3]),
        ([3], [1, 2]),
        ([2], [1, 3]),
        ([4], [1, 2, 3]),
        ([0], [1, 2, 3, 4]),
        # disjoint, both orders
        ([1, 2, 3], [4, 5, 6]),
        ([4, 5, 6], [1, 2, 3]),
        ([1, 2], [3, 4, 5, 6, 7]),
        ([6, 7], [1, 2, 3, 4, 5]),
        # nested ranges
        ([3, 4], [1, 2, 5, 6]),
        ([1, 6], [2, 3, 4, 5]),
        ([1, 2, 5, 6], [3, 4]),
        # duplicates
        ([1, 1], [1, 1]),
        ([1, 1, 1], [1, 1, 1]),
        ([0, 0], [0, 0]),
        ([1, 2, 2], [2, 2, 3]),
        ([1, 1, 3, 3], [1, 1, 3, 3]),
        ([2, 2, 2, 2], [2, 2, 2]),
        # negative / half-integer medians (integer division and truncation bugs)
        ([-3, -2], []),
        ([-5, -3], [-4, -1]),
        ([-(LIM)], [-(LIM) + 1]),
        ([LIM - 1], [LIM]),
        ([-(LIM)], [LIM]),
        ([LIM], [LIM]),
        ([-(LIM)], [-(LIM)]),
        ([-(LIM), LIM], [-(LIM), LIM]),
        # max sizes
        ([-(LIM)] * MAXN, [LIM] * MAXN),
        ([LIM] * MAXN, [LIM] * MAXN),
        ([-(LIM)] * MAXN, [-(LIM)] * MAXN),
        (list(range(1, MAXN + 1)), list(range(MAXN + 1, 2 * MAXN + 1))),
        (list(range(MAXN + 1, 2 * MAXN + 1)), list(range(1, MAXN + 1))),
        (list(range(1, 2 * MAXN, 2)), list(range(2, 2 * MAXN + 1, 2))),
        ([], list(range(-(LIM), -(LIM) + MAXN))),
        ([], list(range(LIM - MAXN + 2, LIM + 1))),
        ([0], list(range(-500, 500))),
        ([-(LIM)], list(range(MAXN))),
        ([LIM], list(range(MAXN))),
        (list(range(MAXN)), [LIM]),
    ]
    for _ in range(200):
        sizes = [0, 1, 2, 3, rng.randint(1, 20), rng.randint(20, MAXN), MAXN]
        m, n = rng.choice(sizes), rng.choice(sizes)
        if m + n == 0:
            n = 1
        cases.append(_gen(rng, m, n, rng.choice(MODES)))
    return cases


def bench(rng):
    # One call is only ~10 binary-search steps, so many cases. Mostly m = n = 1000 with (nearly)
    # distinct values: the partition is rarely hit early, so the search runs ~log2(1000) steps.
    cases = []
    for k in range(4000):
        r = k % 20
        if r < 12:
            m, n = MAXN, MAXN
        elif r < 14:
            m, n = MAXN, MAXN - 1
        elif r < 17:
            m, n = rng.randint(1, 20), MAXN - rng.randint(0, 1)  # very unbalanced
        elif r < 18:
            m, n = 0, MAXN - rng.randint(0, 1)  # one side empty
        else:
            m, n = rng.randint(1, MAXN), rng.randint(1, MAXN)
        cases.append(_gen(rng, m, n, rng.choice(MODES[:4])))  # no "dups": it ends the search early
    return cases


def reference(nums1, nums2):
    merged = sorted(nums1 + nums2)  # timsort merges the two runs in O(m + n)
    k = len(merged)
    if k % 2:
        return float(merged[k // 2])
    return (merged[k // 2 - 1] + merged[k // 2]) / 2
