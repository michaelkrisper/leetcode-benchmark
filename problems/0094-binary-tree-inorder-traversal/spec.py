"""94. Binary Tree Inorder Traversal (Easy) - https://leetcode.com/problems/binary-tree-inorder-traversal/

Constraints: 0 <= number of nodes <= 100, -100 <= Node.val <= 100.
"""
import trees

TITLE = "94. Binary Tree Inorder Traversal"
SIGNATURE = "inorderTraversal(root: TreeNode) -> list<int>"

MAXN = 100


def _vals(rng, n):
    return [rng.randint(-100, 100) for _ in range(n)]


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, _vals(rng, n)))


def tests(rng):
    cases = [
        # LeetCode examples
        [1, None, 2, 3],
        [1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9],
        [],
        [1],
        # edge cases
        [1, 2],
        [1, None, 2],
        [1, 2, 3],
        [3, 1, None, None, 2],
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "left")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: "right")),
        trees.dump(trees.chain(_vals(rng, MAXN), lambda i: ("left", "right")[i % 2])),
    ]
    cases += [_tree(rng, rng.randint(0, MAXN)) for _ in range(200)]
    return [(c,) for c in cases]


def bench(rng):
    # At most 100 nodes per tree, so use many cases.
    return [(_tree(rng, MAXN),) for _ in range(10000)]


def reference(root):
    def walk(node):
        return walk(node.left) + [node.val] + walk(node.right) if node else []

    return walk(trees.build(root))
