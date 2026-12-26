"""148. Sort List (Medium) - https://leetcode.com/problems/sort-list/

Constraints: 0 <= number of nodes <= 5e4, -1e5 <= Node.val <= 1e5.
"""
TITLE = "148. Sort List"
SIGNATURE = "sortList(head: ListNode) -> ListNode"

MAXN = 5 * 10**4
LIM = 10**5


def _vals(rng, n, span=LIM):
    return [rng.randint(-span, span) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [4, 2, 1, 3],
        [-1, 5, 3, 4, 0],
        [],
        # edge cases
        [1],
        [1, 2],
        [2, 1],
        [3, 3, 3],
        [LIM, -LIM],
        list(range(MAXN)),
        list(range(MAXN, 0, -1)),
        [7] * MAXN,
    ]
    cases += [_vals(rng, n) for n in range(2, 70)]
    cases += [_vals(rng, rng.randint(1, 500), rng.choice([2, 50, LIM])) for _ in range(150)]
    cases.append(_vals(rng, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_vals(rng, MAXN),) for _ in range(3)]


def reference(head):
    return sorted(head)
