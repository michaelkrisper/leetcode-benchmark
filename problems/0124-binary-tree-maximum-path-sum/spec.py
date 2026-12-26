"""124. Binary Tree Maximum Path Sum (Hard) - https://leetcode.com/problems/binary-tree-maximum-path-sum/

Constraints: 1 <= number of nodes <= 3e4, -1000 <= Node.val <= 1000.
"""
import trees

TITLE = "124. Binary Tree Maximum Path Sum"
SIGNATURE = "maxPathSum(root: TreeNode) -> int"

MAXN = 3 * 10**4
LIM = 1000


def _vals(rng, n, lo=-LIM, hi=LIM):
    return [rng.randint(lo, hi) for _ in range(n)]


def _tree(rng, n, lo=-LIM, hi=LIM):
    return trees.dump(trees.random_tree(rng, _vals(rng, n, lo, hi)))


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3],
        [-10, 9, 20, None, None, 15, 7],
        # edge cases
        [0],
        [-3],
        [2, -1],
        [-2, 1],
        [-1, -2, -3],
        [1, -2, 3],
        [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1],
        [-10, 5, None, 4, 3],
        trees.dump(trees.chain([LIM] * MAXN, lambda i: "left")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "right")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "left" if i % 2 else "right")),
    ]
    for _ in range(300):
        lo, hi = rng.choice([(-LIM, LIM), (-5, 5), (-LIM, -1), (-1, 3)])
        cases.append(_tree(rng, rng.randint(1, 60), lo, hi))
    cases.append(_tree(rng, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_tree(rng, MAXN),) for _ in range(10)]


def reference(root):
    """Children come after their parent in level order, so walk that order backwards."""
    order = [trees.build(root)]
    for node in order:
        order += [child for child in (node.left, node.right) if child]
    down = {None: 0}  # best sum of a path starting at the node and going down, at least 0
    best = -LIM
    for node in reversed(order):
        a, b = down[node.left], down[node.right]
        best = max(best, node.val + a + b)
        down[node] = max(0, node.val + a, node.val + b)
    return best
