"""114. Flatten Binary Tree to Linked List (Medium) - https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

Constraints: 0 <= number of nodes <= 2000, -100 <= Node.val <= 100, rewire in place.
"""
import trees

TITLE = "114. Flatten Binary Tree to Linked List"
SIGNATURE = "flatten(mut root: TreeNode) -> void"

MAXN = 2000


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, [rng.randint(-100, 100) for _ in range(n)]))


def _chain(n, side):
    return trees.dump(trees.chain([i % 100 for i in range(n)], side))


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 5, 3, 4, None, 6],
        [],
        [0],
        # edge cases
        [1, 2],
        [1, None, 2],
        [1, 2, 3],
        [1, 2, None, 3, None, 4],
        [1, None, 2, 3],
        _chain(MAXN, lambda i: "left"),
        _chain(MAXN, lambda i: "right"),
        _chain(MAXN, lambda i: "left" if i % 2 else "right"),
    ]
    cases += [_tree(rng, rng.randint(1, 60)) for _ in range(200)]
    cases.append(_tree(rng, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_tree(rng, MAXN),) for _ in range(400)]


def reference(root):
    """Pre-order values with an explicit stack, written as a chain of right children."""
    out, stack = [], [trees.build(root)]
    while stack:
        node = stack.pop()
        if node:
            out += [node.val, None]
            stack += [node.right, node.left]
    return out[:-1]
