"""155. Min Stack (Medium) - https://leetcode.com/problems/min-stack/

Constraints: -2^31 <= val <= 2^31 - 1, pop, top and getMin only on non-empty stacks, at most 3e4 calls.
"""
import bisect

TITLE = "155. Min Stack"
SIGNATURE = "class MinStack() { push(val: int) -> void; pop() -> void; top() -> int; getMin() -> int }"

LO, HI = -(2**31), 2**31 - 1
MAXCALLS = 3 * 10**4


def _case(rng, calls, p_push, lo=LO, hi=HI):
    ops, args, size = ["MinStack"], [[]], 0
    for _ in range(calls):
        op = "push" if not size or rng.random() < p_push else rng.choice(("pop", "top", "getMin"))
        size += (op == "push") - (op == "pop")
        ops.append(op)
        args.append([rng.randint(lo, hi)] if op == "push" else [])
    return (ops, args)


def tests(rng):
    cases = [
        # LeetCode example
        (["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"], [[], [-2], [0], [-3], [], [], [], []]),
        # edge cases
        (["MinStack"], [[]]),
        (["MinStack", "push", "push", "getMin", "pop", "getMin"], [[], [0], [0], [], [], []]),
        (["MinStack", "push", "push", "pop", "getMin", "pop", "push", "getMin", "top"],
         [[], [LO], [HI], [], [], [], [HI], [], []]),
        _case(rng, MAXCALLS, 0.5),
        _case(rng, MAXCALLS, 0.25),
    ]
    for _ in range(200):
        span = rng.choice([1, 5, HI])
        cases.append(_case(rng, rng.randint(1, 200), rng.uniform(0.25, 0.8), -span, span))
    return cases


def bench(rng):
    # Max number of calls, stack growing to about 10000 elements or staying short.
    return [_case(rng, MAXCALLS - 1, p) for p in (0.5, 0.5, 0.5, 0.26, 0.26, 0.26) for _ in range(4)]


def reference(ops, args):
    """Plain stack plus a sorted copy of its content."""
    stack, ordered, out = [], [], []
    for op, a in zip(ops, args):
        res = None
        if op == "push":
            stack.append(a[0])
            bisect.insort(ordered, a[0])
        elif op == "pop":
            del ordered[bisect.bisect_left(ordered, stack.pop())]
        elif op == "top":
            res = stack[-1]
        elif op == "getMin":
            res = ordered[0]
        out.append(res)
    return out
