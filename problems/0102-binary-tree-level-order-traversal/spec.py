"""102. Binary Tree Level Order Traversal (Medium) - https://leetcode.com/problems/binary-tree-level-order-traversal/

Constraints: 0 <= number of nodes <= 2000, -1000 <= Node.val <= 1000.
"""
import trees

TITLE = "102. Binary Tree Level Order Traversal"
SIGNATURE = "levelOrder(root: TreeNode) -> list<list<int>>"

MAXN = 2000


def _vals(rng, n):
    return [rng.randint(-1000, 1000) for _ in range(n)]


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, _vals(rng, n)))


def tests(rng):
    cases = [
        # LeetCode examples
        [3, 9, 20, None, None, 15, 7],
        [1],
        [],
        # edge cases
        [1, 2],
        [1, None, 2],
        [1, 2, 3, 4, None, None, 5],
        [0, 0, 0],
        _vals(rng, 1023),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "left")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: ("left", "right")[i % 2])),
        _tree(rng, MAXN),
    ]
    cases += [_tree(rng, rng.randint(0, 100)) for _ in range(200)]
    return [(c,) for c in cases]


def bench(rng):
    # Random shapes (about 20 to 30 levels) and complete trees (11 levels).
    return [(_vals(rng, MAXN) if k % 4 == 3 else _tree(rng, MAXN),) for k in range(500)]


def reference(root):
    """Depth first, sorting the values into their levels."""
    levels = []
    stack = [(trees.build(root), 0)]
    while stack:
        node, depth = stack.pop()
        if not node:
            continue
        if depth == len(levels):
            levels.append([])
        levels[depth].append(node.val)
        stack += [(node.right, depth + 1), (node.left, depth + 1)]
    return levels
