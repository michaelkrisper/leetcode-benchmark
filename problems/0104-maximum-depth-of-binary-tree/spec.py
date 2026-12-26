"""104. Maximum Depth of Binary Tree (Easy) - https://leetcode.com/problems/maximum-depth-of-binary-tree/

Constraints: 0 <= number of nodes <= 1e4, -100 <= Node.val <= 100.
"""
import trees

TITLE = "104. Maximum Depth of Binary Tree"
SIGNATURE = "maxDepth(root: TreeNode) -> int"

MAXN = 10**4


def _vals(rng, n):
    return [rng.randint(-100, 100) for _ in range(n)]


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, _vals(rng, n)))


def tests(rng):
    cases = [
        # LeetCode examples
        [3, 9, 20, None, None, 15, 7],
        [1, None, 2],
        # edge cases
        [],
        [0],
        [1, 2],
        [1, 2, 3, 4],
        [1, 2, 3, None, None, None, 4, 5],
        _vals(rng, 1023),
        _vals(rng, 1024),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "left")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "right")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: ("left", "right")[i % 2])),
        _tree(rng, MAXN),
    ]
    cases += [_tree(rng, rng.randint(0, 100)) for _ in range(200)]
    return [(c,) for c in cases]


def bench(rng):
    return [(_tree(rng, MAXN),) for _ in range(100)]


def reference(root):
    """Pass the depth on from parent to child, depth first."""
    best = 0
    stack = [(trees.build(root), 1)]
    while stack:
        node, depth = stack.pop()
        if node:
            best = max(best, depth)
            stack += [(node.left, depth + 1), (node.right, depth + 1)]
    return best
