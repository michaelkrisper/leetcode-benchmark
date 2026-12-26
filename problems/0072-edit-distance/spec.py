"""72. Edit Distance (Medium) - https://leetcode.com/problems/edit-distance/

Constraints: 0 <= len(word1), len(word2) <= 500, lowercase letters.
"""
import functools

TITLE = "72. Edit Distance"
SIGNATURE = "minDistance(word1: string, word2: string) -> int"

MAXN = 500
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _word(rng, n, alpha=LOWER):
    return "".join(rng.choice(alpha) for _ in range(n))


def _edited(rng, word, k, alpha=LOWER):
    """word after k random edits (at most MAXN characters)."""
    out = list(word)
    for _ in range(k):
        op, i = rng.randrange(3), rng.randint(0, len(out))
        if op == 0 and i < len(out):
            out[i] = rng.choice(alpha)
        elif op == 1 and i < len(out):
            del out[i]
        elif len(out) < MAXN:
            out.insert(i, rng.choice(alpha))
    return "".join(out)


def tests(rng):
    cases = [
        # LeetCode examples
        ("horse", "ros"),
        ("intention", "execution"),
        # edge cases
        ("", ""),
        ("", "a"),
        ("abc", ""),
        ("a", "a"),
        ("a", "b"),
        ("ab", "ba"),
        ("abc", "xabc"),
        ("abc", "abcx"),
        ("sea", "eat"),
        ("a" * MAXN, "a" * MAXN),
        ("a" * MAXN, "b" * MAXN),
        ("a" * MAXN, ""),
        ("ab" * 250, "ba" * 250),
    ]
    for _ in range(200):
        alpha = rng.choice(["ab", "abc", LOWER])
        a = _word(rng, rng.randint(0, 40), alpha)
        b = _word(rng, rng.randint(0, 40), alpha) if rng.random() < 0.4 else _edited(rng, a, rng.randint(0, 10), alpha)
        cases.append((a, b))
    cases.append((_word(rng, MAXN), _word(rng, MAXN)))
    return cases


def bench(rng):
    # The table always has 500 x 500 cells; similar and unrelated words only change the branches.
    cases = []
    for k in range(6):
        a = _word(rng, MAXN)
        b = _edited(rng, a, 60) if k % 2 else ""
        cases.append((a, b + _word(rng, MAXN - len(b))))
    return cases


@functools.cache
def reference(word1, word2):
    """Ukkonen: how far does each diagonal get with 0, 1, 2, ... edits?"""
    n, m = len(word1), len(word2)
    prev, d = {}, 0
    while True:
        cur = {}
        for k in range(-min(d, n), min(d, m) + 1):  # k = position in word2 - position in word1
            i = 0 if d == 0 else max(prev.get(k, -2) + 1, prev.get(k + 1, -2) + 1, prev.get(k - 1, -1))
            i = min(i, n, m - k)
            if i < 0 or i + k < 0:
                continue
            while i < n and i + k < m and word1[i] == word2[i + k]:
                i += 1
            cur[k] = i
        if cur.get(m - n) == n:
            return d
        prev, d = cur, d + 1
