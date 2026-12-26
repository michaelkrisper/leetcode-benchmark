"""1143. Longest Common Subsequence (Medium) - https://leetcode.com/problems/longest-common-subsequence/

Constraints: 1 <= len(text1), len(text2) <= 1000, lowercase letters.
"""
TITLE = "1143. Longest Common Subsequence"
SIGNATURE = "longestCommonSubsequence(text1: string, text2: string) -> int"

MAXN = 1000
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _rand(rng, n, alpha=LOWER):
    return "".join(rng.choices(alpha, k=n))


def _edited(rng, s, p, alpha=LOWER):
    """Copy of s with some characters dropped or replaced."""
    out = [rng.choice(("", rng.choice(alpha))) if rng.random() < p else c for c in s]
    return "".join(out) or s[0]


def tests(rng):
    cases = [
        # LeetCode examples
        ("abcde", "ace"),
        ("abc", "abc"),
        ("abc", "def"),
        # edge cases
        ("a", "a"),
        ("a", "b"),
        ("a", "ba"),
        ("ab", "ba"),
        ("bsbininm", "jmjkbkjkv"),
        ("oxcpqrsvwf", "shmtulqrypy"),
        ("aaaa", "aa"),
        ("abcba", "abcbcba"),
        ("a" * MAXN, "a" * MAXN),
        ("a" * MAXN, "b" * MAXN),
        ("a" * MAXN, "a"),
        (_rand(rng, MAXN), _rand(rng, MAXN)),
    ]
    for _ in range(300):
        alpha = rng.choice(["ab", "abcd", LOWER])
        s = _rand(rng, rng.randint(1, rng.choice([6, 30, 100])), alpha)
        t = _edited(rng, s, 0.3, alpha) if rng.random() < 0.5 else _rand(rng, rng.randint(1, 100), alpha)
        cases.append((s, t))
    return cases


def bench(rng):
    # 1000 x 1000 cells each: unrelated texts, similar texts, small alphabet.
    s = _rand(rng, MAXN)
    similar = (_edited(rng, s, 0.2) + _rand(rng, MAXN))[:MAXN]
    return [(_rand(rng, MAXN), _rand(rng, MAXN)), (s, similar), (_rand(rng, MAXN, "ab"), _rand(rng, MAXN, "ab"))]


def reference(text1, text2):
    """Bit-parallel: zeros of the vector mark where the row of the DP table increases."""
    where = {}
    for i, c in enumerate(text1):
        where[c] = where.get(c, 0) | 1 << i
    mask = (1 << len(text1)) - 1
    row = mask
    for c in text2:
        hits = row & where.get(c, 0)
        row = ((row + hits) | (row - hits)) & mask
    return len(text1) - row.bit_count()
