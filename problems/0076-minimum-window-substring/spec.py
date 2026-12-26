"""76. Minimum Window Substring (Hard) - https://leetcode.com/problems/minimum-window-substring/

Constraints: 1 <= len(s), len(t) <= 1e5, upper- and lowercase letters. LeetCode guarantees a unique
answer; here any window of minimal length is accepted.
"""
import functools
import string
from collections import Counter

TITLE = "76. Minimum Window Substring"
SIGNATURE = "minWindow(s: string, t: string) -> string"

MAXN = 10**5
LETTERS = string.ascii_letters


def _rand(rng, n, alpha=LETTERS):
    return "".join(rng.choices(alpha, k=n))


def tests(rng):
    cases = [
        # LeetCode examples
        ("ADOBECODEBANC", "ABC"),
        ("a", "a"),
        ("a", "aa"),
        # edge cases
        ("a", "b"),
        ("a", "A"),
        ("ab", "a"),
        ("ab", "b"),
        ("abc", "abc"),
        ("abc", "cba"),
        ("aa", "aa"),
        ("bba", "ab"),
        ("aaab", "aab"),
        ("abcabdebac", "cda"),
        ("a" * MAXN, "a" * MAXN),
        ("a" * (MAXN - 1), "a" * MAXN),
        ("b" + "a" * (MAXN - 2) + "c", "bc"),
        ("a" * (MAXN - 1) + "b", "b"),
    ]
    for _ in range(300):
        alpha = rng.choice(["ab", "abc", "abcdeABCDE", LETTERS])
        s = _rand(rng, rng.randint(1, 200), alpha)
        t = "".join(rng.sample(s, rng.randint(1, min(len(s), 30)))) if rng.random() < 0.6 else _rand(rng, rng.randint(1, 15), alpha)
        cases.append((s, t))
    cases.append((_rand(rng, MAXN), _rand(rng, 1000)))
    return cases


def bench(rng):
    # Both pointers cross the whole string whatever the length of t is.
    return [(_rand(rng, MAXN), _rand(rng, k)) for k in (5, 52, 500, 5000, 50000) for _ in range(2)]


@functools.cache
def _shortest(s, t):
    """Length of a minimal window (0 if none), by binary search over the length."""
    need = Counter(t)

    def fits(length):
        have = dict.fromkeys(need, 0)
        missing = len(need)
        for i, c in enumerate(s):
            if c in have:
                have[c] += 1
                missing -= have[c] == need[c]
            if i >= length and (d := s[i - length]) in have:
                missing += have[d] == need[d]
                have[d] -= 1
            if not missing:
                return True
        return False

    if Counter(s) & need != need:
        return 0
    lo, hi = len(t), len(s)
    while lo < hi:
        mid = (lo + hi) // 2
        if fits(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def check(args, got):
    s, t = args
    want = _shortest(s, t)
    if not isinstance(got, str) or len(got) != want:
        return f"expected a window of length {want}"
    if want and (got not in s or Counter(got) & Counter(t) != Counter(t)):
        return "not a window that contains t"
    return True
