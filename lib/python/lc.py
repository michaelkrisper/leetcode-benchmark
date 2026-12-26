"""Harness protocol (shared by all languages).

stdin:  line 1 = reps, line 2 = number of cases, then NARGS lines per case
        (each argument as a LeetCode/JSON literal).
stdout: one result line per case (LeetCode/JSON literal).
stderr: "solve_ns t0 t1 ..." = summed solve time over all cases, per repetition;
        "timer_ns x" = median cost of an empty timed region (subtracted per call by run.py).
Each repetition re-parses the input (untimed) so in-place mutation is safe.
ListNode is encoded as [1,2,3], TreeNode in LeetCode level order [1,null,2].
Node types for problems about identity: see gen.py. Design problems: two lines per case (operation
names, argument lists); the timed part is constructor plus method calls, result null for void.
"""
import json
import sys
import time

MAX_NODES = 10**7


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random


def each(f):
    return lambda v: [f(x) for x in v]


def to_list(v):
    head = None
    for x in reversed(v):
        head = ListNode(x, head)
    return head


def from_list(node):
    out = []
    while node is not None:
        if len(out) >= MAX_NODES:
            raise RuntimeError("list too long (cycle?)")
        out.append(node.val)
        node = node.next
    return out


def to_tree(v):
    if not v or v[0] is None:
        return None
    root = TreeNode(v[0])
    queue, qi, i = [root], 0, 1
    while i < len(v):
        node = queue[qi]
        qi += 1
        if v[i] is not None:
            node.left = TreeNode(v[i])
            queue.append(node.left)
        i += 1
        if i < len(v) and v[i] is not None:
            node.right = TreeNode(v[i])
            queue.append(node.right)
        i += 1
    return root


def from_tree(root):
    out, queue, qi = [], [root], 0
    while qi < len(queue):
        node = queue[qi]
        qi += 1
        if node is None:
            out.append(None)
            continue
        if len(out) >= MAX_NODES:
            raise RuntimeError("tree too large (cycle?)")
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


# ---- node types about identity ----

def _node_at(head, k):
    """k-th node, None for k < 0."""
    for _ in range(k):
        head = head.next
    return head if k >= 0 else None


def _link_tail(head, target):
    if head is None:
        return target
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = target
    return head


def to_cycle(v):
    head = to_list(v[0])
    return _link_tail(head, _node_at(head, v[1]))


def to_join(v, other):
    return _link_tail(to_list(v[0]), _node_at(other, v[1]))


def _walk(head):
    """Distinct nodes along next, stops at a cycle."""
    nodes, seen = [], set()
    while head is not None and id(head) not in seen:
        seen.add(id(head))
        nodes.append(head)
        head = head.next
    return nodes


def list_index(node, head):
    """Index of node in the list, -1 for None, -2 for a node that is not part of it."""
    if node is None:
        return -1
    return next((i for i, x in enumerate(_walk(head)) if x is node), -2)


def to_random(v):
    nodes = [Node(val) for val, _ in v]
    for i, (_, r) in enumerate(v):
        nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
        nodes[i].random = None if r is None else nodes[r]
    return nodes[0] if nodes else None


def _from_random(nodes):
    index = {id(x): i for i, x in enumerate(nodes)}
    return [[x.val, None if x.random is None else index.get(id(x.random), -1)] for x in nodes]


def from_copy(copy, orig):
    """Encoded copy, or a message if it shares nodes with the original or the original was changed."""
    old, new = _walk(orig), _walk(copy)
    ids = {id(x) for x in old}
    if any(id(x) in ids or id(x.random) in ids for x in new):
        return "not a deep copy"
    out = _from_random(new)
    return out if out == _from_random(old) else "copy and original differ after the call"


def flat(root):
    """Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node. Returns val, left and right."""
    out, stack = ([0], [0], [0]), [(root, 0, 0)]
    while stack:
        node, parent, side = stack.pop()
        if node:
            n = len(out[0])
            for column, x in zip(out, (node.val, 0, 0)):
                column.append(x)
            if parent:
                out[side][parent] = n
            stack += (node.right, n, 2), (node.left, n, 1)
    return out


def tree(t):
    nodes = [None] + [TreeNode(v) for v in t[0][1:]]
    for node, left, right in zip(nodes[1:], t[1][1:], t[2][1:]):
        node.left, node.right = nodes[left], nodes[right]
    return nodes[1] if len(nodes) > 1 else None


def _tree_nodes(root):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is not None:
            yield node
            stack += (node.right, node.left)


def find_node(v, root):
    return next(x for x in _tree_nodes(root) if x.val == v)


def tree_val(node, root):
    if node is None:
        return None
    return next((x.val for x in _tree_nodes(root) if x is node), "not a node of the input tree")


# ---- design problems ----

def load_calls(cls, ops, args):
    return args[0], [(getattr(cls, op), a) for op, a in zip(ops[1:], args[1:])], ops


def play(cls, a):
    ctor, calls, ops = a
    obj = cls(*ctor)
    return ops, [f(obj, *args) for f, args in calls]


def call_results(r, voids):
    ops, res = r
    return [None] + [None if op in voids else x for op, x in zip(ops[1:], res)]


def dumps(x):
    return json.dumps(x, separators=(",", ":"), ensure_ascii=False)


def timer_overhead():
    samples = []
    for _ in range(2001):
        t0 = time.perf_counter_ns()
        samples.append(time.perf_counter_ns() - t0)
    return sorted(samples)[1000]


def run(nargs, parse, solve, fmt=dumps):
    sys.stderr.write(f"timer_ns {timer_overhead()}\n")
    inp = sys.stdin
    reps = int(inp.readline())
    n = int(inp.readline())
    times = [0] * reps
    out = sys.stdout
    for _ in range(n):
        lines = [inp.readline().rstrip("\n") for _ in range(nargs)]
        res = None
        for r in range(reps):
            res = None
            args = parse(lines)
            t0 = time.perf_counter_ns()
            res = solve(args)
            times[r] += time.perf_counter_ns() - t0
        out.write(fmt(res) + "\n")
    out.flush()
    sys.stderr.write("solve_ns " + " ".join(map(str, times)) + "\n")
