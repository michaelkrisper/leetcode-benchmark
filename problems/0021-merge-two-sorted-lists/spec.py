"""21. Merge Two Sorted Lists (Easy) - https://leetcode.com/problems/merge-two-sorted-lists/

Constraints: 0 <= len(list1), len(list2) <= 50, -100 <= Node.val <= 100, both sorted ascending.
"""
TITLE = "21. Merge Two Sorted Lists"
SIGNATURE = "mergeTwoLists(list1: ListNode, list2: ListNode) -> ListNode"

MAXN = 50


def _sorted(rng, n, lo=-100, hi=100):
    return sorted(rng.randint(lo, hi) for _ in range(n))


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 2, 4], [1, 3, 4]),
        ([], []),
        ([], [0]),
        # edge cases
        ([0], []),
        ([1], [2]),
        ([2], [1]),
        ([5, 5, 5], [5, 5]),
        ([1, 2, 3], [4, 5, 6]),
        ([4, 5, 6], [1, 2, 3]),
        ([-100] * MAXN, [100] * MAXN),
        ([100] * MAXN, [-100] * MAXN),
        ([0] * MAXN, [0] * MAXN),
    ]
    for _ in range(200):
        span = rng.choice([2, 10, 100])
        cases.append((_sorted(rng, rng.randint(0, MAXN), -span, span), _sorted(rng, rng.randint(0, MAXN), -span, span)))
    return cases


def bench(rng):
    # Lists are tiny (<= 50 nodes), so use many cases.
    return [(_sorted(rng, MAXN), _sorted(rng, MAXN)) for _ in range(10000)]


def reference(list1, list2):
    return sorted(list1 + list2)
