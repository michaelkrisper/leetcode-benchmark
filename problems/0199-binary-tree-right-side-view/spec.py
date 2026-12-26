"""199. Binary Tree Right Side View (Medium) - https://leetcode.com/problems/binary-tree-right-side-view/

Constraints: 0 <= number of nodes <= 100, -100 <= Node.val <= 100.
"""
import trees

TITLE = "199. Binary Tree Right Side View"
SIGNATURE = "rightSideView(root: TreeNode) -> list<int>"

MAXN = 100


def _vals(rng, n):
    return [rng.randint(-100, 100) for _ in range(n)]


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, _vals(rng, n)))


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3, None, 5, None, 4],
        [1, 2, 3, 4, None, None, None, 5],
        [1, None, 3],
        [],
        # edge cases
        [7],
        [1, 2],
        [1, 2, 3, 4],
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
    """Depth first, right child first: the first node seen at each depth is visible."""
    out = []
    stack = [(trees.build(root), 0)]
    while stack:
        node, depth = stack.pop()
        if node:
            if depth == len(out):
                out.append(node.val)
            stack += [(node.left, depth + 1), (node.right, depth + 1)]
    return out
