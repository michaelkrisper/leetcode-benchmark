"""49. Group Anagrams (Medium) - https://leetcode.com/problems/group-anagrams/

Constraints: 1 <= n <= 1e4, 0 <= len(strs[i]) <= 100, lowercase letters.
Any order of groups and within a group is accepted.
"""
import functools
from collections import Counter

TITLE = "49. Group Anagrams"
SIGNATURE = "groupAnagrams(strs: string[]) -> list<list<string>>"

MAXN = 10**4
MAXLEN = 100
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _strs(rng, n, lo, hi, alpha=LOWER, group=4):
    """About n / group random words, each repeated as shuffled copies."""
    words = [[rng.choice(alpha) for _ in range(rng.randint(lo, hi))] for _ in range(max(1, n // group))]
    out = []
    for _ in range(n):
        w = rng.choice(words)
        rng.shuffle(w)
        out.append("".join(w))
    return out


def tests(rng):
    cases = [
        # LeetCode examples
        ["eat", "tea", "tan", "ate", "nat", "bat"],
        [""],
        ["a"],
        # edge cases
        ["", ""],
        ["", "a", ""],
        ["a", "a", "a"],
        ["ab", "ba", "abb", "bab", "aab"],
        ["a", "b", "c"],
        ["abc", "abcd", "ab"],
        ["ac", "bb"],  # same length and letter sum
        ["duh", "ill"],
        ["z" * MAXLEN, "z" * MAXLEN, "z" * (MAXLEN - 1)],
    ]
    for _ in range(100):
        cases.append(_strs(rng, rng.randint(1, 100), 0, rng.choice([3, 10, MAXLEN]), rng.choice(["ab", LOWER])))
    cases.append(_strs(rng, MAXN, 0, 10))
    return [(c,) for c in cases]


def bench(rng):
    # Max number of strings: short words (hashing dominates) and max length (sorting dominates).
    return [(_strs(rng, MAXN, *span),) for span in ((3, 10), (3, 10), (20, 50), (MAXLEN, MAXLEN)) for _ in range(2)]


@functools.cache
def _groups(strs):
    groups = {}
    for s in strs:
        groups.setdefault(frozenset(Counter(s).items()), []).append(s)
    return sorted(sorted(g) for g in groups.values())


def check(args, got):
    if not (isinstance(got, list) and all(isinstance(g, list) and all(isinstance(s, str) for s in g) for g in got)):
        return "expected a list of string lists"
    want = _groups(tuple(args[0]))
    return sorted(sorted(g) for g in got) == want or f"expected {len(want)} groups, got {len(got)}"
