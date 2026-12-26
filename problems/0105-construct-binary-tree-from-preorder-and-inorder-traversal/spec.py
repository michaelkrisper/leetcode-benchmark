"""105. Construct Binary Tree from Preorder and Inorder Traversal (Medium) - https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

Constraints: 1 <= n <= 3000, -3000 <= values <= 3000, unique, both lists describe the same tree.
"""
import trees

TITLE = "105. Construct Binary Tree from Preorder and Inorder Traversal"
SIGNATURE = "buildTree(preorder: int[], inorder: int[]) -> TreeNode"

MAXN = 3000


def _vals(rng, n):
    return rng.sample(range(-MAXN, MAXN + 1), n)


def _lists(root):
    """(preorder, inorder) of a tree of any depth."""
    pre, ino, stack = [], [], []
    node = root
    while node or stack:
        while node:
            pre.append(node.val)
            stack.append(node)
            node = node.left
        node = stack.pop()
        ino.append(node.val)
        node = node.right
    return (pre, ino)


def _case(rng, n):
    return _lists(trees.random_tree(rng, _vals(rng, n)))


def tests(rng):
    cases = [
        # LeetCode examples
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([-1], [-1]),
        # edge cases
        ([1, 2], [2, 1]),
        ([1, 2], [1, 2]),
        ([1, 2, 3], [2, 1, 3]),
        ([1, 2, 3], [3, 2, 1]),
        ([1, 2, 3], [1, 2, 3]),
        ([1, 2, 3], [2, 3, 1]),
        ([1, 2, 3], [1, 3, 2]),
        _lists(trees.chain(_vals(rng, MAXN), lambda i: "left")),
        _lists(trees.chain(_vals(rng, MAXN), lambda i: "right")),
        _lists(trees.chain(_vals(rng, MAXN), lambda i: ("left", "right")[i % 2])),
        _case(rng, MAXN),
    ]
    cases += [_case(rng, rng.randint(1, 60)) for _ in range(200)]
    return cases


def bench(rng):
    return [_case(rng, MAXN) for _ in range(250)]


def reference(preorder, inorder):
    """Split at the root's in-order position, with an explicit work list."""
    at = {v: i for i, v in enumerate(inorder)}
    root = trees.Node(preorder[0])
    work = [(root, 0, 0, len(inorder))]  # node, its preorder index, its in-order range
    while work:
        node, p, lo, hi = work.pop()
        mid = at[node.val]
        if lo < mid:
            node.left = trees.Node(preorder[p + 1])
            work.append((node.left, p + 1, lo, mid))
        if mid + 1 < hi:
            q = p + 1 + mid - lo
            node.right = trees.Node(preorder[q])
            work.append((node.right, q, mid + 1, hi))
    return trees.dump(root)
