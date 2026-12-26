"""236. Lowest Common Ancestor of a Binary Tree (Medium) - https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

Constraints: 2 <= n <= 1e5, -1e9 <= Node.val <= 1e9, unique values, p != q, both in the tree.
"""
import trees

TITLE = "236. Lowest Common Ancestor of a Binary Tree"
SIGNATURE = "lowestCommonAncestor(root: TreeNode, p: TreeRef, q: TreeRef) -> TreeVal"

MAXN = 10**5
LIM = 10**9


def _vals(rng, n, span=LIM):
    return rng.sample(range(-span, span + 1), n)


def tests(rng):
    cases = [
        # LeetCode examples
        ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1),
        ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4),
        ([1, 2], 1, 2),
        # edge cases
        ([1, 2], 2, 1),
        ([1, None, 2], 1, 2),
        ([1, 2, 3], 2, 3),
        ([1, 2, 3], 3, 2),
        ([-LIM, 0, LIM], LIM, 0),
    ]
    # every pair of nodes in small trees
    for n in range(2, 8):
        for _ in range(3):
            vals = _vals(rng, n, 50)
            tree = trees.dump(trees.random_tree(rng, vals))
            cases += [(tree, p, q) for p in vals for q in vals if p != q]
    for _ in range(100):
        vals = _vals(rng, rng.randint(2, 200))
        cases.append((trees.dump(trees.random_tree(rng, vals)), *rng.sample(vals, 2)))
    # paths of maximum depth
    vals = _vals(rng, MAXN)
    for side in (lambda i: "left", lambda i: "right", lambda i: ("left", "right")[i % 2]):
        cases.append((trees.dump(trees.chain(vals, side)), vals[-1], vals[MAXN // 2]))
    return cases


def bench(rng):
    # p and q are among the last 10 % in in-order, so most of the tree has to be searched.
    cases = []
    for _ in range(5):
        vals = _vals(rng, MAXN)
        cases.append((trees.dump(trees.random_tree(rng, vals)), *rng.sample(vals[-MAXN // 10:], 2)))
    vals = _vals(rng, MAXN)
    cases.append((trees.dump(trees.chain(vals, lambda i: rng.choice(("left", "right")))), vals[-1], vals[-2]))
    return cases


def reference(root, p, q):
    """Parent table; the first ancestor of q that is also one of p."""
    parent = {root[0]: None}
    queue = [trees.build(root)]
    for node in queue:
        for child in (node.left, node.right):
            if child:
                parent[child.val] = node.val
                queue.append(child)
    above = set()
    while p is not None:
        above.add(p)
        p = parent[p]
    while q not in above:
        q = parent[q]
    return q
