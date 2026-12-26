"""22. Generate Parentheses (Medium) - https://leetcode.com/problems/generate-parentheses/

Constraints: 1 <= n <= 8. Any order of the strings is accepted.
"""
import functools

TITLE = "22. Generate Parentheses"
SIGNATURE = "generateParenthesis(n: int) -> list<string>"

MAXN = 8


def tests(rng):
    return [(n,) for n in (3, 1, 2, 4, 5, 6, 7, 8)]


def bench(rng):
    # Only 8 inputs exist; repeat the largest one (1430 strings).
    return [(MAXN,)] * 100


@functools.cache
def _all(n):
    """First pair encloses i pairs, the other n - 1 - i follow."""
    if n == 0:
        return [""]
    return sorted(f"({a}){b}" for i in range(n) for a in _all(i) for b in _all(n - 1 - i))


def check(args, got):
    want = _all(args[0])
    if not (isinstance(got, list) and all(isinstance(s, str) for s in got)):
        return "expected a list of strings"
    return sorted(got) == want or f"expected {len(want)} strings {want[:5]}..."
