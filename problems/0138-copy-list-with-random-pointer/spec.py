"""138. Copy List with Random Pointer (Medium) - https://leetcode.com/problems/copy-list-with-random-pointer/

Constraints: 0 <= n <= 1000, -1e4 <= Node.val <= 1e4, random is null or a node of the list.
Nodes are [val, index of the random node or null].
"""
TITLE = "138. Copy List with Random Pointer"
SIGNATURE = "copyRandomList(head: RandomList) -> RandomList"

MAXN = 1000


def _rand(rng, n, p_null=0.1, span=10**4):
    return [[rng.randint(-span, span), None if rng.random() < p_null else rng.randrange(n)] for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
        [[1, 1], [2, 1]],
        [[3, None], [3, 0], [3, None]],
        # edge cases
        [],
        [[1, None]],
        [[1, 0]],
        [[0, 1], [0, 0]],
        [[5, None]] * 4,
        [[i, i] for i in range(MAXN)],
        [[i, MAXN - 1 - i] for i in range(MAXN)],
        _rand(rng, MAXN, 1),
    ]
    cases += [_rand(rng, rng.randint(1, 60), rng.choice([0, 0.2, 0.8]), rng.choice([1, 10**4])) for _ in range(200)]
    return [(c,) for c in cases]


def bench(rng):
    return [(_rand(rng, MAXN),) for _ in range(200)]


def reference(head):
    """The harness checks that no original node is reachable from the copy and that the original is unchanged."""
    return head
