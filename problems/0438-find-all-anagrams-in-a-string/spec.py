"""438. Find All Anagrams in a String (Medium) - https://leetcode.com/problems/find-all-anagrams-in-a-string/

Constraints: 1 <= len(s), len(p) <= 3e4, lowercase letters. Any order of the indices is accepted.
"""
from itertools import accumulate

TITLE = "438. Find All Anagrams in a String"
SIGNATURE = "findAnagrams(s: string, p: string) -> list<int>"

MAXN = 3 * 10**4
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _rand(rng, n, alpha):
    return "".join(rng.choices(alpha, k=n))


def _periodic(rng, n, word):
    """Shuffled copies of word in a row: many anagrams of it."""
    out = []
    while len(out) < n:
        out += rng.sample(word, len(word))
    return "".join(out[:n])


def tests(rng):
    cases = [
        # LeetCode examples
        ("cbaebabacd", "abc"),
        ("abab", "ab"),
        # edge cases
        ("a", "a"),
        ("a", "b"),
        ("a", "ab"),
        ("ab", "ba"),
        ("aaaa", "aa"),
        ("aab", "aba"),
        ("abc", "abcd"),
        ("baa", "aa"),
        ("abacbabc", "abc"),
        ("a" * MAXN, "a"),
        ("a" * MAXN, "a" * MAXN),
        ("a" * MAXN, "a" * (MAXN // 2)),
        ("a" * MAXN, "b" * MAXN),
    ]
    for _ in range(300):
        alpha = rng.choice(["ab", "abc", LOWER])
        p = _rand(rng, rng.randint(1, rng.choice([3, 10, 50])), alpha)
        n = rng.randint(1, 300)
        cases.append((_periodic(rng, n, p) if rng.random() < 0.3 else _rand(rng, n, alpha), p))
    return cases


def bench(rng):
    # Max length text with short patterns (many hits) and long patterns.
    cases = []
    for k in range(30):
        m = (3, 26, 1000)[k % 3]
        p = _rand(rng, m, "abc" if m == 3 else LOWER)
        cases.append((_rand(rng, MAXN, "abc") if m == 3 else _periodic(rng, MAXN, p), p))
    return cases


def check(args, got):
    """Letter counts of a window as one big number (16 bits per letter), from prefix sums."""
    s, p = args
    weight = {c: 1 << 16 * i for i, c in enumerate(LOWER)}
    prefix = [0, *accumulate(weight[c] for c in s)]
    goal, m = sum(weight[c] for c in p), len(p)
    want = [i for i in range(len(s) - m + 1) if prefix[i + m] - prefix[i] == goal]
    if not (isinstance(got, list) and all(type(x) is int for x in got)):
        return "expected a list of ints"
    return sorted(got) == want or f"expected {len(want)} indices {want[:5]}..."
