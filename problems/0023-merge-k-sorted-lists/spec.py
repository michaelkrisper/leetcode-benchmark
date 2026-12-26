"""23. Merge k Sorted Lists (Hard) - https://leetcode.com/problems/merge-k-sorted-lists/

Constraints: 0 <= k <= 1e4, 0 <= len(lists[i]) <= 500, -1e4 <= lists[i][j] <= 1e4,
sum of lengths <= 1e4, every list sorted ascending.
"""
TITLE = "23. Merge k Sorted Lists"
SIGNATURE = "mergeKLists(lists: ListNode[]) -> ListNode"

MAXK = 10**4
MAXLEN = 500
TOTAL = 10**4
LIM = 10**4


def _lists(rng, lengths, span=LIM):
    return [sorted(rng.randint(-span, span) for _ in range(n)) for n in lengths]


def tests(rng):
    cases = [
        # LeetCode examples
        [[1, 4, 5], [1, 3, 4], [2, 6]],
        [],
        [[]],
        # edge cases
        [[], []],
        [[], [1]],
        [[1], []],
        [[], [], [3], []],
        [[2], [1]],
        [[1, 2, 3]],
        [[5, 5], [5], [5, 5, 5]],
        [[-LIM], [LIM], [0]],
        [[]] * MAXK,
        _lists(rng, [1] * MAXK),
        _lists(rng, [MAXLEN] * (TOTAL // MAXLEN)),
    ]
    for _ in range(200):
        k = rng.randint(1, 20)
        cases.append(_lists(rng, [rng.randint(0, 20) for _ in range(k)], rng.choice([3, 100, LIM])))
    return [(c,) for c in cases]


def bench(rng):
    # Always 1e4 nodes in total, split into few long up to many single-node lists.
    return [(_lists(rng, [TOTAL // k] * k),) for k in (20, 100, 1000, MAXK) for _ in range(5)]


def reference(lists):
    return sorted(x for l in lists for x in l)
