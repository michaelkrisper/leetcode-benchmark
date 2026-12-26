"""226. Invert Binary Tree (Easy) - https://leetcode.com/problems/invert-binary-tree/

Constraints: 0 <= number of nodes <= 100, -100 <= Node.val <= 100.
"""
import trees

TITLE = "226. Invert Binary Tree"
SIGNATURE = "invertTree(root: TreeNode) -> TreeNode"

MAXN = 100


def _vals(rng, n):
    return [rng.randint(-100, 100) for _ in range(n)]


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, _vals(rng, n)))


def tests(rng):
    cases = [
        # LeetCode examples
        [4, 2, 7, 1, 3, 6, 9],
        [2, 1, 3],
        [],
        # edge cases
        [1],
        [1, 2],
        [1, None, 2],
        [1, 2, 3, None, 4],
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "left")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "right")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "left" if i % 2 else "right")),
        _vals(rng, MAXN),  # complete tree
    ]
    cases += [_tree(rng, rng.randint(1, MAXN)) for _ in range(250)]
    return [(c,) for c in cases]


def bench(rng):
    # At most 100 nodes per tree, so use many cases.
    return [(_tree(rng, MAXN),) for _ in range(10000)]


def reference(root):
    """Level by level: list every level from right to left (nulls included)."""
    out = []
    level = [trees.build(root)]
    while any(level):
        out += [node.val if node else None for node in level]
        level = [child for node in level if node for child in (node.right, node.left)]
    while out and out[-1] is None:
        out.pop()
    return out
