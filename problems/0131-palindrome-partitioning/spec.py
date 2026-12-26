"""131. Palindrome Partitioning (Medium) - https://leetcode.com/problems/palindrome-partitioning/

Constraints: 1 <= len(s) <= 16, lowercase letters. Any order of the partitions is accepted.
"""
import functools

TITLE = "131. Palindrome Partitioning"
SIGNATURE = "partition(s: string) -> list<list<string>>"

MAXN = 16


def _rand(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def tests(rng):
    cases = [
        # LeetCode examples
        "aab", "a",
        # edge cases
        "aa", "ab", "aba", "abba", "abc", "aaaa", "racecar", "abcdefghijklmnop", "ab" * 8, "a" * 12,
    ]
    for _ in range(200):
        cases.append(_rand(rng, rng.randint(1, 10), rng.choice(["ab", "aaab", "abc"])))
    cases.append(_rand(rng, MAXN, "ab"))
    return [(s,) for s in cases]


def bench(rng):
    # One worst case (2^15 partitions) and random strings with far fewer results.
    return [("a" * MAXN,)] + [(_rand(rng, MAXN, "ab"),) for _ in range(50)]


@functools.cache
def _all(s):
    """Partitions of every prefix, extended by each palindrome that ends there."""
    parts = [[()]]
    for end in range(1, len(s) + 1):
        pieces = [(i, s[i:end]) for i in range(end) if s[i:end] == s[i:end][::-1]]
        parts.append([p + (piece,) for i, piece in pieces for p in parts[i]])
    return sorted(parts[-1])


def check(args, got):
    if not (isinstance(got, list) and all(isinstance(p, list) and all(isinstance(x, str) for x in p) for p in got)):
        return "expected a list of string lists"
    want = _all(args[0])
    return sorted(map(tuple, got)) == want or f"expected {len(want)} partitions {want[:3]}..."
