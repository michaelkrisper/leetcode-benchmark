"""20. Valid Parentheses (Easy) - https://leetcode.com/problems/valid-parentheses/

Constraints: 1 <= len(s) <= 1e4, s consists of '()[]{}' only.
"""
import functools

TITLE = "20. Valid Parentheses"
SIGNATURE = "isValid(s: string) -> bool"

MAXN = 10**4
PAIRS = ("()", "[]", "{}")


def _balanced(rng, n, p_open):
    """Valid string of even length n; larger p_open nests deeper."""
    out, stack = [], []
    for left in range(n, 0, -1):
        if not stack or (len(stack) < left and rng.random() < p_open):
            o, c = rng.choice(PAIRS)
            out.append(o)
            stack.append(c)
        else:
            out.append(stack.pop())
    return "".join(out)


def _break(rng, s, lo=0):
    """Replace one bracket at index >= lo by a different one (always invalid)."""
    i = rng.randrange(lo, len(s))
    return s[:i] + rng.choice([c for c in "()[]{}" if c != s[i]]) + s[i + 1:]


def tests(rng):
    half = MAXN // 2
    cases = [
        # LeetCode examples
        "()", "()[]{}", "(]", "([])", "([)]",
        # edge cases
        "(", ")", "[", "]", "{", "}", "((", "))", ")(", "}{", "(}", "{[]}", "(((", "(()", "())", "[(])", "()]",
        "{[()]}", "{[()]}[", "]{[()]}",
        # max sizes
        "(" * MAXN, ")" * MAXN, "()" * half, "(" * half + ")" * half, "(" * half + ")" * (half - 1) + "]",
        "(" * (half + 1) + ")" * (half - 1), "[" + "{}" * (half - 1) + "]",
    ]
    for _ in range(200):
        s = _balanced(rng, 2 * rng.choice([1, 2, rng.randint(3, 10), rng.randint(10, 200)]), rng.uniform(0.3, 0.9))
        cases.append(rng.choice([s, _break(rng, s), s[1:], s[:-1]]))
    for _ in range(100):
        cases.append("".join(rng.choice("()[]{}") for _ in range(rng.randint(1, 8))))
    return [(s,) for s in cases if s]


def bench(rng):
    # Max length and either valid or broken only in the last 1 %, so the whole string is scanned.
    cases = []
    for k in range(300):
        s = _balanced(rng, MAXN, (0.3, 0.5, 0.7)[k % 3])
        cases.append((_break(rng, s, MAXN - MAXN // 100) if k % 10 == 9 else s,))
    return cases


@functools.cache
def reference(s):
    """Delete adjacent pairs until nothing changes."""
    prev = None
    while s != prev:
        prev = s
        for p in PAIRS:
            s = s.replace(p, "")
    return s == ""
