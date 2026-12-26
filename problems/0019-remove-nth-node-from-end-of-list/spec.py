"""19. Remove Nth Node From End of List (Medium) - https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Constraints: 1 <= sz <= 30, 0 <= Node.val <= 100, 1 <= n <= sz.
"""
TITLE = "19. Remove Nth Node From End of List"
SIGNATURE = "removeNthFromEnd(head: ListNode, n: int) -> ListNode"

MAXN = 30


def _vals(rng, n):
    return [rng.randint(0, 100) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 2, 3, 4, 5], 2),
        ([1], 1),
        ([1, 2], 1),
        # edge cases
        ([1, 2], 2),
        ([1, 2, 3], 3),
        ([7, 7, 7, 7], 2),
        ([0, 100], 1),
    ]
    # every (size, n) combination
    cases += [(_vals(rng, sz), n) for sz in range(1, MAXN + 1) for n in range(1, sz + 1)]
    return cases


def bench(rng):
    # At most 30 nodes per list, so a call takes well under a microsecond natively: many cases.
    return [(_vals(rng, MAXN), rng.randint(1, MAXN)) for _ in range(30000)]


def reference(head, n):
    del head[-n]
    return head
