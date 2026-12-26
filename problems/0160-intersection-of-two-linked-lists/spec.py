"""160. Intersection of Two Linked Lists (Easy) - https://leetcode.com/problems/intersection-of-two-linked-lists/

Constraints: 1 <= m, n <= 3e4, 1 <= Node.val <= 1e5. headB is [own values, k]: the own nodes are
followed by node k of list A, -1 = no intersection. The returned node is reported as its index in A.
"""
TITLE = "160. Intersection of Two Linked Lists"
SIGNATURE = "getIntersectionNode(headA: SharedList, headB: JoinList) -> ListIndex"

MAXN = 3 * 10**4


def _case(rng, own_a, own_b, common, span=10**5):
    a = [rng.randint(1, span) for _ in range(own_a + common)]
    return (a, [[rng.randint(1, span) for _ in range(own_b)], own_a if common else -1])


def tests(rng):
    cases = [
        # LeetCode examples
        ([4, 1, 8, 4, 5], [[5, 6, 1], 2]),
        ([1, 9, 1, 2, 4], [[3], 3]),
        ([2, 6, 4], [[1, 5], -1]),
        # edge cases
        ([1], [[1], -1]),  # equal values, different nodes
        ([1], [[], 0]),
        ([1, 2, 3], [[], 0]),
        ([1, 2, 3], [[], 2]),
        ([1, 2, 3], [[1, 2, 3], -1]),
        ([7, 7, 7], [[7, 7], 1]),
        _case(rng, MAXN, MAXN, 0),
        _case(rng, MAXN, 1, 0),
        _case(rng, 0, 0, MAXN),
        _case(rng, MAXN - 1, 0, 1),
        _case(rng, 0, MAXN - 1, 1),
    ]
    cases += [_case(rng, a, b, c, 2) for a in range(6) for b in range(6) for c in range(4) if a + c and b + c]
    for _ in range(100):
        cases.append(_case(rng, rng.randint(1, 200), rng.randint(1, 200), rng.choice([0, 1, rng.randint(1, 200)])))
    return cases


def bench(rng):
    # Both lists at max length; the intersection starts late or does not exist.
    cases = []
    for k in range(40):
        common = rng.randint(1, MAXN // 10) if k % 4 else 0
        cases.append(_case(rng, MAXN - common, rng.randint(MAXN // 2, MAXN - common), common))
    return cases


def reference(headA, headB):
    """The intersection is part of the input encoding."""
    return headB[1]
