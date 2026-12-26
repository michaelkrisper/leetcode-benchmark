"""3. Longest Substring Without Repeating Characters (Medium) - https://leetcode.com/problems/longest-substring-without-repeating-characters/

Constraints: 0 <= s.length <= 5e4, s consists of English letters, digits, symbols and spaces
(printable ASCII 32..126).
"""
TITLE = "3. Longest Substring Without Repeating Characters"
SIGNATURE = "lengthOfLongestSubstring(s: string) -> int"

N = 5 * 10**4
PRINTABLE = "".join(map(chr, range(32, 127)))
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _rand(rng, n, alphabet):
    return "".join(rng.choices(alphabet, k=n))


def _cycle(chars, n):
    return (chars * (n // len(chars) + 1))[:n]


def _perm(rng, alphabet=PRINTABLE):
    return "".join(rng.sample(alphabet, len(alphabet)))


def _perms(rng, n, alphabet=PRINTABLE):
    """Concatenated random permutations: long windows, window start jumps by varying amounts."""
    parts, size = [], 0
    while size < n:
        parts.append(_perm(rng, alphabet))
        size += len(alphabet)
    return "".join(parts)[:n]


def _mirror(n, alphabet=PRINTABLE):
    """abc..zz..cba repeated: each repeat's last occurrence is just behind, then far before the window."""
    return _cycle(alphabet + alphabet[::-1], n)


def tests(rng):
    cases = [
        # LeetCode examples
        ("abcabcbb",),
        ("bbbbb",),
        ("pwwkew",),
        # edge cases
        ("",),
        (" ",),
        ("a",),
        ("  ",),
        ("au",),
        ("aab",),
        ("dvdf",),
        ("abba",),  # stale last-seen index before the window start must not move it back
        ("tmmzuxt",),
        ("abcdefg",),
        ("abcdeafghij",),  # longest run at the end
        ("abcdefgha",),
        ("a b c",),
        ('"\\"\\',),  # JSON escapes
        ("!@#$%^&*()_+-=[]{};':\",./<>?\\|`~",),
        ("0123456789",),
        (PRINTABLE,),
        (PRINTABLE + PRINTABLE,),
        (PRINTABLE[::-1] + PRINTABLE,),
        (PRINTABLE + "~",),
        ("~" + PRINTABLE,),
        (PRINTABLE[:50] + PRINTABLE[49::-1],),
        ("a" * N,),
        (" " * N,),
        (_cycle(PRINTABLE, N),),
        (_mirror(N),),
        (_cycle("ab", N),),
        ("x" * (N - 95) + PRINTABLE,),
        (PRINTABLE + "x" * (N - 95),),
    ]
    alphabets = [PRINTABLE, LOWER, "ab", "abc", "a b", "0123456789", PRINTABLE[:40]]
    for _ in range(200):
        n = rng.choice([0, 1, 2, rng.randint(3, 20), rng.randint(20, 300), rng.randint(300, 3000)])
        kind = rng.random()
        if kind < 0.7:
            s = _rand(rng, n, rng.choice(alphabets))
        elif kind < 0.85:
            s = _perms(rng, n, rng.choice([PRINTABLE, LOWER, "abcde"]))
        else:
            k = rng.randint(1, 95)
            s = _mirror(n, "".join(rng.sample(PRINTABLE, k)))
        cases.append((s,))
    cases.append((_rand(rng, N, PRINTABLE),))
    cases.append((_perms(rng, N),))
    return cases


def bench(rng):
    cases = []
    for _ in range(25):
        cases.append((_rand(rng, N, PRINTABLE),))  # full alphabet, short windows, frequent jumps
        cases.append((_perms(rng, N),))  # windows up to 95 long
    for alphabet in (LOWER, "ab", "0123456789", PRINTABLE[:40]):
        for _ in range(3):
            cases.append((_rand(rng, N, alphabet),))
    cases += [
        ("a" * N,),
        (_cycle(PRINTABLE, N),),
        (_mirror(N),),
        (_cycle("ab", N),),
        ("x" * (N - 95) + PRINTABLE,),
        (_perms(rng, N, LOWER),),
    ]
    return cases


def reference(s):
    # Independent of the last-seen-index solutions: shrink the window from the left with a set.
    window, lo, best = set(), 0, 0
    for c in s:
        while c in window:
            window.remove(s[lo])
            lo += 1
        window.add(c)
        best = max(best, len(window))
    return best
