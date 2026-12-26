"""437. Path Sum III (Medium) - https://leetcode.com/problems/path-sum-iii/

Constraints: 0 <= number of nodes <= 1000, -1e9 <= Node.val <= 1e9, -1000 <= targetSum <= 1000.
"""
import trees

TITLE = "437. Path Sum III"
SIGNATURE = "pathSum(root: TreeNode, targetSum: int) -> int"

MAXN = 1000
LIM = 10**9


def _tree(rng, n, span):
    return trees.dump(trees.random_tree(rng, [rng.randint(-span, span) for _ in range(n)]))


def _chain(vals, side):
    return trees.dump(trees.chain(vals, side))


def tests(rng):
    cases = [
        # LeetCode examples
        ([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1], 8),
        ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], 22),
        # edge cases
        ([], 0),
        ([], 1),
        ([1], 1),
        ([1], 0),
        ([0], 0),
        ([-5], -5),
        ([1, 2], 2),
        ([1, 2], 3),
        ([1, -1, None, 1, None, -1], 0),
        ([0, 1, 1], 1),
        ([LIM, LIM, None, 294967296, None, LIM, None, LIM, None, LIM], 0),  # overflows an int32
        (_chain([LIM] * MAXN, lambda i: "left"), 0),
        (_chain([0] * MAXN, lambda i: "right"), 0),  # largest possible result
        (_chain([rng.randint(-3, 3) for _ in range(MAXN)], lambda i: "left" if i % 2 else "right"), 2),
    ]
    for _ in range(300):
        span = rng.choice([1, 5, 100])
        cases.append((_tree(rng, rng.randint(0, rng.choice([6, 30, 200])), span), rng.randint(-2 * span, 2 * span)))
    return cases


def bench(rng):
    # Max size, small values so that paths with the target sum do occur.
    return [(_tree(rng, MAXN, 10), rng.randint(-20, 20)) for _ in range(200)]


def reference(root, targetSum):
    """For every node the sums of all paths ending there."""
    count = 0
    stack = [(trees.build(root), [])]
    while stack:
        node, sums = stack.pop()
        if node:
            sums = [s + node.val for s in sums] + [node.val]
            count += sums.count(targetSum)
            stack += [(node.left, sums), (node.right, sums)]
    return count
