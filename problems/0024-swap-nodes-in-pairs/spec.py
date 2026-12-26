"""24. Swap Nodes in Pairs (Medium) - https://leetcode.com/problems/swap-nodes-in-pairs/

Constraints: 0 <= number of nodes <= 100, 0 <= Node.val <= 100.
"""
TITLE = "24. Swap Nodes in Pairs"
SIGNATURE = "swapPairs(head: ListNode) -> ListNode"

MAXN = 100


def _vals(rng, n):
    return [rng.randint(0, 100) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3, 4],
        [],
        [1],
        [1, 2, 3],
        # edge cases
        [1, 2],
        [0, 0, 0, 0, 0],
    ]
    cases += [_vals(rng, n) for n in range(MAXN + 1)]
    return [(c,) for c in cases]


def bench(rng):
    # Lists are tiny (<= 100 nodes), so use many cases.
    return [(_vals(rng, MAXN),) for _ in range(10000)]


def reference(head):
    out = []
    for i in range(0, len(head), 2):
        out += head[i:i + 2][::-1]
    return out
