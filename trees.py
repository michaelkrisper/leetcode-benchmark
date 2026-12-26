"""Binary tree helpers for spec.py files (level-order lists as on LeetCode: [1,null,2])."""


class Node:
    __slots__ = ("val", "left", "right")

    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(vals):
    """Level-order list -> Node or None."""
    if not vals:
        return None
    it = iter(vals)
    root = Node(next(it))
    queue = [root]
    for node in queue:
        for side in ("left", "right"):
            v = next(it, None)
            if v is not None:
                child = Node(v)
                setattr(node, side, child)
                queue.append(child)
    return root


def dump(root):
    """Node or None -> level-order list without trailing nulls."""
    out, queue = [], [root]
    for node in queue:
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            queue += (node.left, node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def random_tree(rng, inorder):
    """Randomly shaped tree with the given in-order values (sorted values give a BST); depth O(log n)."""
    if not inorder:
        return None
    k = rng.randrange(len(inorder))
    return Node(inorder[k], random_tree(rng, inorder[:k]), random_tree(rng, inorder[k + 1:]))


def chain(vals, side):
    """Path from the root down; side(i) -> "left" or "right" for the i-th step."""
    root = node = Node(vals[0]) if vals else None
    for i, v in enumerate(vals[1:]):
        child = Node(v)
        setattr(node, side(i), child)
        node = child
    return root
