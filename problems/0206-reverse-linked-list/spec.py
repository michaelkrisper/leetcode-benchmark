"""206. Reverse Linked List (Easy) - https://leetcode.com/problems/reverse-linked-list/

Constraints: 0 <= number of nodes <= 5000, -5000 <= Node.val <= 5000.
"""
TITLE = "206. Reverse Linked List"
SIGNATURE = "reverseList(head: ListNode) -> ListNode"

MAXN = 5000
LIM = 5000


def _vals(rng, n):
    return [rng.randint(-LIM, LIM) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3, 4, 5],
        [1, 2],
        [],
        # edge cases
        [1],
        [0, 0],
        [-LIM, LIM, 0],
        _vals(rng, MAXN),
    ]
    cases += [_vals(rng, n) for n in range(60)]
    return [(c,) for c in cases]


def bench(rng):
    return [(_vals(rng, MAXN),) for _ in range(500)]


def reference(head):
    return head[::-1]
