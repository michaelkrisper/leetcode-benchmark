"""543. Diameter of Binary Tree (Easy) - https://leetcode.com/problems/diameter-of-binary-tree/

Constraints: 1 <= number of nodes <= 1e4, -100 <= Node.val <= 100.
"""
import trees

TITLE = "543. Diameter of Binary Tree"
SIGNATURE = "diameterOfBinaryTree(root: TreeNode) -> int"

MAXN = 10**4


def _vals(rng, n):
    return [rng.randint(-100, 100) for _ in range(n)]


def _tree(rng, n):
    return trees.dump(trees.random_tree(rng, _vals(rng, n)))


def _two_arms(rng, n):
    """The longest path does not go through the root."""
    top = trees.Node(0, trees.chain(_vals(rng, n // 2), lambda i: "left"))
    top.left.right = trees.chain(_vals(rng, n - n // 2 - 1), lambda i: "left" if i % 2 else "right")
    return trees.dump(top)


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 3, 4, 5],
        [1, 2],
        # edge cases
        [1],
        [1, None, 2],
        [1, 2, 3],
        [1, 2, None, 3, None, 4],
        [1, 2, 3, 4, 5, None, None, 6, None, None, 7],
        trees.dump(trees.chain([0] * MAXN, lambda i: "left")),
        trees.dump(trees.chain([0] * MAXN, lambda i: "right" if i % 2 else "left")),
        _two_arms(rng, MAXN),
        _two_arms(rng, 10),
        _tree(rng, MAXN),
    ]
    cases += [_tree(rng, rng.randint(1, rng.choice([6, 30, 300]))) for _ in range(300)]
    return [(c,) for c in cases]


def bench(rng):
    return [(_tree(rng, MAXN),) for _ in range(80)]


def _farthest(neighbours, start):
    seen, level, steps = {start}, [start], -1
    while level:
        steps, last = steps + 1, level[0]
        level = [v for u in level for v in neighbours[u] if v not in seen]
        seen.update(level)
    return last, steps


def reference(root):
    """Farthest node from anywhere, then the farthest one from there."""
    nodes = [trees.build(root)]
    neighbours = [[]]
    for i, node in enumerate(nodes):
        for child in (node.left, node.right):
            if child:
                neighbours[i].append(len(nodes))
                neighbours.append([i])
                nodes.append(child)
    return _farthest(neighbours, _farthest(neighbours, 0)[0])[1]
