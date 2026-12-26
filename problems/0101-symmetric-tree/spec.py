"""101. Symmetric Tree (Easy) - https://leetcode.com/problems/symmetric-tree/

Constraints: 1 <= number of nodes <= 1000, -100 <= Node.val <= 100.
"""
import trees

TITLE = "101. Symmetric Tree"
SIGNATURE = "isSymmetric(root: TreeNode) -> bool"

MAXN = 1000


def _vals(rng, n, span=100):
    return [rng.randint(-span, span) for _ in range(n)]


def _mirrored(node):
    return node and trees.Node(node.val, _mirrored(node.right), _mirrored(node.left))


def _symmetric(rng, half):
    """Level-order list of a symmetric tree with the given left subtree."""
    return trees.dump(trees.Node(rng.randint(-100, 100), half, _mirrored(half)))


def _spoiled(rng, vals):
    """Change the value of one node in the last quarter of the level order (not the root)."""
    at = [i for i, v in enumerate(vals) if v is not None and i > 0]
    i = rng.choice(at[-max(1, len(at) // 4):])
    return vals[:i] + [vals[i] + 1 if vals[i] < 100 else vals[i] - 1] + vals[i + 1:]


def tests(rng):
    half = MAXN // 2 - 1
    zigzag = _symmetric(rng, trees.chain(_vals(rng, half), lambda i: ("left", "right")[i % 2]))
    cases = [
        # LeetCode examples
        [1, 2, 2, 3, 4, 4, 3],
        [1, 2, 2, None, 3, None, 3],
        # edge cases
        [1],
        [1, 2],
        [1, None, 2],
        [1, 2, 2],
        [1, 2, 3],
        [1, 2, 2, 3, None, None, 3],
        [1, 2, 2, 3, None, 3],
        [1, 2, 2, 2, None, 2],  # same values, different shape
        [5, 4, 1, None, 1, None, 4, 2, None, 2, None],
        _symmetric(rng, trees.chain(_vals(rng, half), lambda i: "left")),
        zigzag,
        _spoiled(rng, zigzag),
        trees.dump(trees.chain([1] * MAXN, lambda i: "left")),
    ]
    for _ in range(250):
        tree = _symmetric(rng, trees.random_tree(rng, _vals(rng, rng.randint(0, 30), rng.choice([1, 100]))))
        cases.append(_spoiled(rng, tree) if len(tree) > 1 and rng.random() < 0.4 else tree)
    for _ in range(50):
        cases.append(trees.dump(trees.random_tree(rng, [1] * rng.randint(1, 8))))
    return [(c,) for c in cases]


def bench(rng):
    # Really symmetric trees, so all 499 pairs of nodes are compared.
    return [(_symmetric(rng, trees.random_tree(rng, _vals(rng, MAXN // 2 - 1))),) for _ in range(1200)]


def reference(root):
    """Swap all children and compare the level-order lists."""
    tree = trees.build(root)
    before = trees.dump(tree)
    queue = [tree]
    for node in queue:
        node.left, node.right = node.right, node.left
        queue += [child for child in (node.left, node.right) if child]
    return trees.dump(tree) == before
