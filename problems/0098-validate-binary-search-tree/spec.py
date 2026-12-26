"""98. Validate Binary Search Tree (Medium) - https://leetcode.com/problems/validate-binary-search-tree/

Constraints: 1 <= number of nodes <= 1e4, -2^31 <= Node.val <= 2^31 - 1.
"""
import trees

TITLE = "98. Validate Binary Search Tree"
SIGNATURE = "isValidBST(root: TreeNode) -> bool"

MAXN = 10**4
LO, HI = -(2**31), 2**31 - 1


def _sorted(rng, n, lo=LO, hi=HI):
    return sorted(rng.sample(range(lo, hi + 1), n))


def _spoiled(rng, vals, i):
    """Make the i-th in-order value (i > 0) not larger than its predecessor."""
    return vals[:i] + [max(LO, vals[i - 1] - rng.choice([0, 1, 1000]))] + vals[i + 1:]


def tests(rng):
    big = _sorted(rng, MAXN)
    cases = [
        # LeetCode examples
        [2, 1, 3],
        [5, 1, 4, None, None, 3, 6],
        # edge cases
        [0],
        [LO],
        [HI],
        [LO, None, HI],
        [HI, LO],
        [LO, LO],
        [HI, None, HI],
        [1, 1],
        [1, None, 1],
        [2, 2, 2],
        [5, 4, 6, None, None, 3, 7],  # 3 is fine for its parent but not for the root
        [3, 1, 5, 0, 2, 4, 6],
        [3, 1, 5, 0, 4, 2, 6],
        trees.dump(trees.chain(big, lambda i: "right")),
        trees.dump(trees.chain(big[::-1], lambda i: "left")),
        trees.dump(trees.chain(big, lambda i: "left")),
    ]
    for _ in range(300):
        n = rng.randint(1, 40)
        vals = _sorted(rng, n, -100, 100)
        if n > 1 and rng.random() < 0.5:
            vals = _spoiled(rng, vals, rng.randrange(1, n))
        cases.append(trees.dump(trees.random_tree(rng, vals)))
    return [(c,) for c in cases]


def bench(rng):
    # Valid, or invalid only at the very last in-order node, so every node is visited.
    cases = []
    for k in range(80):
        vals = _sorted(rng, MAXN)
        cases.append((trees.dump(trees.random_tree(rng, _spoiled(rng, vals, MAXN - 1) if k % 4 == 3 else vals)),))
    return cases


def reference(root):
    """Bottom-up with the value range of every subtree."""
    queue = [trees.build(root)]
    for node in queue:
        queue += [child for child in (node.left, node.right) if child]
    span = {}
    for node in reversed(queue):
        lo = hi = node.val
        if node.left:
            lo, left_hi = span[node.left]
            if left_hi >= node.val:
                return False
        if node.right:
            right_lo, hi = span[node.right]
            if right_lo <= node.val:
                return False
        span[node] = (lo, hi)
    return True
