"""32. Longest Valid Parentheses (Hard) - https://leetcode.com/problems/longest-valid-parentheses/

Constraints: 0 <= len(s) <= 3e4, s consists of '(' and ')'.
"""
TITLE = "32. Longest Valid Parentheses"
SIGNATURE = "longestValidParentheses(s: string) -> int"

MAXN = 3 * 10**4


def _rand(rng, n, p_open=0.5):
    return "".join("(" if rng.random() < p_open else ")" for _ in range(n))


def tests(rng):
    half = MAXN // 2
    cases = [
        # LeetCode examples
        "(()", ")()())", "",
        # edge cases
        "(", ")", "()", ")(", "((", "))", "()()", "(())", "()(()", "()(())", "(()(", "())()()", "((()))())", ")()())()()(",
        # max sizes
        "(" * MAXN, ")" * MAXN, "()" * half, "(" * half + ")" * half, ")" * half + "(" * half, "(()" * (MAXN // 3),
    ]
    cases += ["".join("()"[m >> i & 1] for i in range(n)) for n in range(1, 8) for m in range(1 << n)]
    cases += [_rand(rng, rng.randint(1, 300), rng.uniform(0.3, 0.7)) for _ in range(200)]
    cases.append(_rand(rng, MAXN))
    return [(s,) for s in cases]


def bench(rng):
    # Every algorithm scans all characters; vary the bias so the stack stays short or grows.
    return [(_rand(rng, MAXN, (0.45, 0.5, 0.55)[k % 3]),) for k in range(99)]


def reference(s):
    """Two counters, once from each side (independent of the index stack in the solutions)."""
    best = 0
    for text, opener in ((s, "("), (reversed(s), ")")):
        opened = closed = 0
        for c in text:
            if c == opener:
                opened += 1
            else:
                closed += 1
            if opened == closed:
                best = max(best, 2 * closed)
            elif closed > opened:
                opened = closed = 0
    return best
