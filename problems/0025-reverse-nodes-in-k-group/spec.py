"""25. Reverse Nodes in k-Group (Hard) - https://leetcode.com/problems/reverse-nodes-in-k-group/

Constraints: 1 <= k <= n <= 5000, 0 <= Node.val <= 1000.
"""
TITLE = "25. Reverse Nodes in k-Group"
SIGNATURE = "reverseKGroup(head: ListNode, k: int) -> ListNode"

MAXN = 5000


def _vals(rng, n):
    return [rng.randint(0, 1000) for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        ([1, 2, 3, 4, 5], 2),
        ([1, 2, 3, 4, 5], 3),
        # edge cases
        ([1], 1),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2, 3], 2),
        ([1, 2, 3, 4], 4),
        ([1, 2, 3, 4, 5], 4),
        (_vals(rng, MAXN), 1),
        (_vals(rng, MAXN), 2),
        (_vals(rng, MAXN), MAXN - 1),
        (_vals(rng, MAXN), MAXN),
    ]
    cases += [(_vals(rng, n), k) for n in range(1, 21) for k in range(1, n + 1)]
    return cases


def bench(rng):
    # Max length with small to full-length groups.
    return [(_vals(rng, MAXN), k) for k in (2, 3, 10, 100, 1000, MAXN) for _ in range(30)]


def reference(head, k):
    out = []
    for i in range(0, len(head), k):
        group = head[i:i + k]
        out += group[::-1] if len(group) == k else group
    return out
