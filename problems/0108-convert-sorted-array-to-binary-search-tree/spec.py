"""108. Convert Sorted Array to Binary Search Tree (Easy) - https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/

Constraints: 1 <= n <= 1e4, -1e4 <= nums[i] <= 1e4, strictly increasing. Any height-balanced BST is accepted.
"""
import trees

TITLE = "108. Convert Sorted Array to Binary Search Tree"
SIGNATURE = "sortedArrayToBST(nums: int[]) -> TreeNode"

MAXN = 10**4
LIM = 10**4


def _sorted(rng, n):
    return sorted(rng.sample(range(-LIM, LIM + 1), n))


def tests(rng):
    cases = [
        # LeetCode examples
        [-10, -3, 0, 5, 9],
        [1, 3],
        # edge cases
        [0],
        [-LIM, LIM],
        list(range(MAXN)),
    ]
    cases += [list(range(n)) for n in range(1, 40)]
    cases += [_sorted(rng, rng.randint(1, 300)) for _ in range(150)]
    cases.append(_sorted(rng, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_sorted(rng, MAXN),) for _ in range(50)]


def check(args, got):
    """The in-order values are nums and no two subtrees of a node differ by more than one level."""
    if not (isinstance(got, list) and all(v is None or type(v) is int for v in got)):
        return "expected a tree"
    root = trees.build(got)
    inorder, stack, node = [], [], root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        inorder.append(node.val)
        node = node.right
    if inorder != args[0]:
        return "in-order traversal differs from nums"
    queue = [root]
    for node in queue:
        queue += [child for child in (node.left, node.right) if child]
    height = {None: 0}
    for node in reversed(queue):
        left, right = height[node.left], height[node.right]
        if abs(left - right) > 1:
            return f"not balanced at node {node.val}"
        height[node] = 1 + max(left, right)
    return True
