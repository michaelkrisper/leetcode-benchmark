"""139. Word Break (Medium) - https://leetcode.com/problems/word-break/

Constraints: 1 <= len(s) <= 300, 1 <= len(wordDict) <= 1000, 1 <= len(wordDict[i]) <= 20,
lowercase letters, distinct words.
"""
TITLE = "139. Word Break"
SIGNATURE = "wordBreak(s: string, wordDict: list<string>) -> bool"

MAXN = 300
MAXW = 1000
MAXLEN = 20


def _case(rng, n, words, lo, hi, alpha, broken):
    """s is glued together from dictionary words; broken: one of its last letters is replaced by
    one that no word contains."""
    pool = set()
    while len(pool) < words:
        pool.add("".join(rng.choice(alpha) for _ in range(rng.randint(lo, hi))))
    pool = sorted(pool)
    rng.shuffle(pool)
    s = rng.choice(pool)
    while len(s) < n:
        s += rng.choice(pool)
    s = s[:n]
    if broken:
        i = rng.randrange(max(0, n - 5), n)
        s = s[:i] + "z" + s[i + 1:]
    return (s, pool)


def tests(rng):
    cases = [
        # LeetCode examples
        ("leetcode", ["leet", "code"]),
        ("applepenapple", ["apple", "pen"]),
        ("catsandog", ["cats", "dog", "sand", "and", "cat"]),
        # edge cases
        ("a", ["a"]),
        ("a", ["b"]),
        ("a", ["aa"]),
        ("aa", ["a"]),
        ("ab", ["a"]),
        ("cars", ["car", "ca", "rs"]),
        ("aaaaaaa", ["aaaa", "aaa"]),
        ("abcd", ["a", "abc", "b", "cd"]),
        ("goalspecial", ["go", "goal", "goals", "special"]),
        ("a" * MAXN, ["a" * k for k in range(1, MAXLEN + 1)]),
        ("a" * (MAXN - 1) + "b", ["a" * k for k in range(1, MAXLEN + 1)]),
        ("a" * MAXN, ["a" * 7, "a" * 11]),
    ]
    for _ in range(300):
        n = rng.randint(1, 40)
        cases.append(_case(rng, n, rng.randint(1, 6), 1, rng.randint(3, 6), rng.choice(["ab", "abc"]), rng.random() < 0.2))
    cases.append(_case(rng, MAXN, MAXW, 5, MAXLEN, "ab", False))
    return cases


def bench(rng):
    # Max sizes. The DP always fills all positions; every second string fails only at its end.
    return [_case(rng, MAXN, MAXW, 5, MAXLEN, ("ab", "abcdefgh")[k // 2 % 2], k % 2 == 1) for k in range(300)]


def reference(s, wordDict):
    """Backwards: can the suffix from i be split, word lengths grouped by first letter."""
    words = set(wordDict)
    sizes = {}
    for w in words:
        sizes.setdefault(w[0], set()).add(len(w))
    ok = [False] * len(s) + [True]
    for i in range(len(s) - 1, -1, -1):
        ok[i] = any(i + k <= len(s) and ok[i + k] and s[i:i + k] in words for k in sizes.get(s[i], ()))
    return ok[0]
