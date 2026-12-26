"""142. Linked List Cycle II (Medium) - https://leetcode.com/problems/linked-list-cycle-ii/

Constraints: 0 <= n <= 1e4, -1e5 <= Node.val <= 1e5. Input is [values, pos]: the tail links back to
node pos, -1 = no cycle. The returned node is reported as its index, null as -1.
"""
TITLE = "142. Linked List Cycle II"
SIGNATURE = "detectCycle(head: CycleList) -> ListIndex"

MAXN = 10**4


def _case(rng, n, pos, span=10**5):
    return ([[rng.randint(-span, span) for _ in range(n)], pos],)


def tests(rng):
    cases = [
        # LeetCode examples
        ([[3, 2, 0, -4], 1],),
        ([[1, 2], 0],),
        ([[1], -1],),
        # edge cases
        ([[], -1],),
        ([[1], 0],),
        ([[1, 2], -1],),
        ([[1, 2], 1],),
        ([[5, 5, 5, 5], -1],),
        ([[5, 5, 5, 5], 2],),
        _case(rng, MAXN, -1),
        _case(rng, MAXN, 0),
        _case(rng, MAXN, MAXN - 1),
        _case(rng, MAXN, MAXN // 2),
    ]
    # every tail and cycle length
    cases += [_case(rng, n, pos, 2) for n in range(1, 15) for pos in range(-1, n)]
    for _ in range(100):
        n = rng.randint(1, 300)
        cases.append(_case(rng, n, rng.randrange(-1, n)))
    return cases


def bench(rng):
    # Max length; every fourth list has no cycle, the others close at a random node.
    return [_case(rng, MAXN, rng.randrange(MAXN) if k % 4 else -1) for k in range(150)]


def reference(head):
    """The cycle is part of the input encoding."""
    return head[1]
