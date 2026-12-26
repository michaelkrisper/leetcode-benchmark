"""5. Longest Palindromic Substring (Medium) - https://leetcode.com/problems/longest-palindromic-substring/

Constraints: 1 <= s.length <= 1000, s consists of only digits and English letters.
Several answers can be valid ("bab" / "aba"), so check() verifies instead of comparing.
"""
import string

TITLE = "5. Longest Palindromic Substring"
SIGNATURE = "longestPalindrome(s: string) -> string"

ALPHA = string.ascii_letters + string.digits
N = 1000


def _rand(rng, n, alphabet=ALPHA):
    return "".join(rng.choice(alphabet) for _ in range(n))


def _planted(rng, n, plen, alphabet=ALPHA):
    """Random string of length n with a palindrome of length plen planted at a random position."""
    half = _rand(rng, plen // 2, alphabet)
    pal = half + (rng.choice(alphabet) if plen % 2 else "") + half[::-1]
    pos = rng.randint(0, n - plen)
    return _rand(rng, pos, alphabet) + pal + _rand(rng, n - plen - pos, alphabet)


def tests(rng):
    """LeetCode examples + edge cases + random cases (list of argument tuples)."""
    cases = [
        # LeetCode examples
        ("babad",),
        ("cbbd",),
        # edge cases
        ("a",),
        ("Z",),
        ("7",),
        ("ab",),
        ("aa",),
        ("aA",),  # case-sensitive
        ("abb",),
        ("bba",),
        ("aaaa",),
        ("aaaaa",),
        ("abcba",),
        ("abccba",),
        ("racecar",),
        ("12321",),
        ("1221x",),
        ("abacdfgdcaba",),  # reverse-LCS trap: "abacd...dcaba" shares "aba...aba" with its reverse
        ("aacabdkacaa",),  # another reverse-LCS trap
        ("forgeeksskeegfor",),
        ("xyzabcdcbaq",),
        ("ccc",),
        ("abcdbbfcba",),
        ("aaabaaaa",),
        ("bananas",),
        ("noonracecar",),  # odd one is longer than the earlier even one
        ("racecarnoon",),
        ("abcdefgfedcbaz" * 2,),
        # max size
        ("a" * N,),
        ("a" * (N - 1) + "b",),
        ("b" + "a" * (N - 1),),
        ("ab" * (N // 2),),
        ("abc" * (N // 3) + "a",),
        (ALPHA * (N // len(ALPHA)) + ALPHA[: N % len(ALPHA)],),  # no palindrome longer than 1
        (_planted(rng, N, N),),  # whole string is a palindrome
        (_planted(rng, N, N - 1),),
        ("x" + _planted(rng, N - 1, N - 1),),  # palindrome ends at the last char
        (_planted(rng, N - 1, N - 1) + "x",),  # palindrome starts at the first char
    ]
    for _ in range(200):
        n = rng.choice([1, 2, 3, rng.randint(4, 20), rng.randint(20, 200), rng.randint(200, N)])
        alphabet = rng.choice([ALPHA, ALPHA, "ab", "abc", "aA", "0123456789"])
        if n >= 3 and rng.random() < 0.4:
            cases.append((_planted(rng, n, rng.randint(2, n), alphabet),))
        else:
            cases.append((_rand(rng, n, alphabet),))
    return cases


def bench(rng):
    """Large inputs at the constraint limits (list of argument tuples)."""
    cases = []
    cases += [(_rand(rng, N),) for _ in range(40)]
    cases += [(_rand(rng, N, a),) for a in ("ab", "abc", "abcd", "aA", "01") for _ in range(8)]
    cases += [(_planted(rng, N, rng.randint(50, N)),) for _ in range(20)]
    # adversarial: expand-around-center is quadratic on these
    cases += [
        ("a" * N,),
        ("a" * (N // 2 - 1) + "b" + "a" * (N // 2),),
        ("ab" * (N // 2),),
        ("abba" * (N // 4),),
        ("aab" * (N // 3) + "a",),
        ("abcb" * (N // 4),),
    ]
    return cases


def _max_len(s):
    """Manacher: length of the longest palindromic substring in O(n)."""
    t = "^#" + "#".join(s) + "#$"
    p = [0] * len(t)
    c = r = 0
    for i in range(1, len(t) - 1):
        if i < r:
            p[i] = min(r - i, p[2 * c - i])
        while t[i + p[i] + 1] == t[i - p[i] - 1]:
            p[i] += 1
        if i + p[i] > r:
            c, r = i, i + p[i]
    return max(p)


def check(args, got):
    (s,) = args
    if not isinstance(got, str):
        return "expected a string"
    if got != got[::-1]:
        return f"{got!r} is not a palindrome"
    if got not in s:
        return f"{got!r} is not a substring of s"
    want = _max_len(s)
    if len(got) != want:
        return f"length {len(got)}, longest palindrome has length {want}"
    return True
