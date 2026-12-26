"""230. Kth Smallest Element in a BST (Medium) - https://leetcode.com/problems/kth-smallest-element-in-a-bst/

Constraints: 1 <= k <= n <= 1e4, 0 <= Node.val <= 1e4, distinct values.
"""
import trees

TITLE = "230. Kth Smallest Element in a BST"
SIGNATURE = "kthSmallest(root: TreeNode, k: int) -> int"

MAXN = 10**4
MAXV = 10**4


def _bst(rng, n):
    return trees.dump(trees.random_tree(rng, sorted(rng.sample(range(MAXV + 1), n))))


def tests(rng):
    up = list(range(MAXN))
    cases = [
        # LeetCode examples
        ([3, 1, 4, None, 2], 1),
        ([5, 3, 6, 2, 4, None, None, 1], 3),
        # edge cases
        ([1], 1),
        ([2, 1], 1),
        ([2, 1], 2),
        ([1, None, 2], 2),
        (trees.dump(trees.chain(up, lambda i: "right")), MAXN),
        (trees.dump(trees.chain(up[::-1], lambda i: "left")), 1),
        (trees.dump(trees.chain(up[::-1], lambda i: "left")), MAXN),
    ]
    for _ in range(200):
        n = rng.randint(1, rng.choice([5, 30, 300]))
        cases.append((_bst(rng, n), rng.randint(1, n)))
    cases.append((_bst(rng, MAXN), rng.randint(1, MAXN)))
    return cases


def bench(rng):
    # Large k, so that almost the whole tree is traversed.
    return [(_bst(rng, MAXN), rng.randint(MAXN * 9 // 10, MAXN)) for _ in range(100)]


def reference(root, k):
    return sorted(x for x in root if x is not None)[k - 1]
