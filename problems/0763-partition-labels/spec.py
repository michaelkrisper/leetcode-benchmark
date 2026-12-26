"""763. Partition Labels (Medium) - https://leetcode.com/problems/partition-labels/

Constraints: 1 <= len(s) <= 500, lowercase letters.
"""
TITLE = "763. Partition Labels"
SIGNATURE = "partitionLabels(s: string) -> list<int>"

MAXN = 500
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _parts(rng, n):
    """Consecutive segments with disjoint letters."""
    letters = rng.sample(LOWER, 26)
    out = []
    while letters and len(out) < n:
        k = rng.randint(1, min(8, len(letters)))
        group, letters = letters[:k], letters[k:]
        out += rng.choices(group, k=rng.randint(1, max(1, n // 5)))
    return "".join((out + [out[-1]] * n)[:n])


def tests(rng):
    cases = [
        # LeetCode examples
        "ababcbacadefegdehijhklij",
        "eccbbbbdec",
        # edge cases
        "a",
        "aa",
        "ab",
        "aba",
        "abc",
        "abab",
        "abbacc",
        "caedbdedda",
        LOWER,
        LOWER + LOWER[::-1],
        "a" * MAXN,
        "a" * (MAXN - 1) + "b",
    ]
    for _ in range(200):
        n = rng.randint(1, rng.choice([10, 60, MAXN]))
        cases.append(_parts(rng, n) if rng.random() < 0.7 else "".join(rng.choices(LOWER, k=n)))
    return [(s,) for s in cases]


def bench(rng):
    # Strings are short (<= 500), so use many cases.
    return [(_parts(rng, MAXN),) for _ in range(3000)]


def reference(s):
    """Merge the overlapping first-to-last intervals of the letters."""
    spans = sorted((s.index(c), s.rindex(c)) for c in set(s))
    merged = [list(spans[0])]
    for first, last in spans[1:]:
        if first <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], last)
        else:
            merged.append([first, last])
    return [last - first + 1 for first, last in merged]
