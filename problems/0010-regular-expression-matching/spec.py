"""10. Regular Expression Matching (Hard) - https://leetcode.com/problems/regular-expression-matching/

Constraints: 1 <= s.length <= 20, 1 <= p.length <= 20, s only lowercase letters,
p only lowercase letters, '.' and '*', every '*' is preceded by a letter or '.'.
"""
import functools
import itertools
import re
import string

TITLE = "10. Regular Expression Matching"
SIGNATURE = "isMatch(s: string, p: string) -> bool"

MAXLEN = 20
LOWER = string.ascii_lowercase
_P_OK = re.compile(r"(?:[a-z.]\*?)+")


def _valid(s, p):
    return (1 <= len(s) <= MAXLEN and 1 <= len(p) <= MAXLEN
            and all(c in LOWER for c in s) and _P_OK.fullmatch(p) is not None)


def _tokens(rng, n, alpha, star, dot):
    """Pattern of exactly n chars as tokens like 'a', '.', 'b*', '.*'."""
    toks, length = [], 0
    while length < n:
        c = "." if rng.random() < dot else rng.choice(alpha)
        if length + 2 <= n and rng.random() < star:
            toks.append(c + "*")
            length += 2
        else:
            toks.append(c)
            length += 1
    return toks


def _derive(rng, toks, alpha, n_s):
    """A string of length n_s (random if None) matched by the pattern, or None."""
    stars = [i for i, t in enumerate(toks) if t.endswith("*")]
    fixed = len(toks) - len(stars)
    if n_s is None:
        n_s = rng.randint(max(1, fixed), MAXLEN) if stars else fixed
    extra = n_s - fixed
    if extra < 0 or (extra and not stars) or n_s < 1:
        return None
    reps = [0] * len(toks)
    for _ in range(extra):
        reps[rng.choice(stars)] += 1
    out = []
    for t, k in zip(toks, reps):
        k = k if t.endswith("*") else 1
        out += [rng.choice(alpha) if t[0] == "." else t[0] for _ in range(k)]
    return "".join(out)


def _mutate(rng, s, alpha, keep_len):
    i = rng.randrange(len(s))
    op = 0 if keep_len else rng.randrange(3)
    if op == 0:
        s = s[:i] + rng.choice(alpha) + s[i + 1:]
    elif op == 1 and len(s) > 1:
        s = s[:i] + s[i + 1:]
    elif len(s) < MAXLEN:
        s = s[:i] + rng.choice(alpha) + s[i:]
    return s


def _case(rng, n_s, n_p, alpha, star, dot, mode):
    """mode: 'match' (s derived from p), 'near' (derived + one edit), 'random'.
    For derived s, n_s is dropped if no pattern of length n_p can produce it."""
    for attempt in itertools.count():
        toks = _tokens(rng, n_p, alpha, star, dot)
        p = "".join(toks)
        if mode == "random":
            s = "".join(rng.choice(alpha) for _ in range(n_s))
        else:
            s = _derive(rng, toks, alpha, n_s if attempt < 100 else None)
            if s is None:
                continue
            if mode == "near":
                s = _mutate(rng, s, alpha, n_s is not None)
        if _valid(s, p):
            return (s, p)


def _adversarial(rng, n_s=MAXLEN, n_p=MAXLEN):
    """Many stars over a run of one letter, failing (or passing) only at the end."""
    c = rng.choice(LOWER)
    s = c * (n_s - 1) + rng.choice([c, rng.choice(LOWER)])
    toks, length = [], 0
    while length < n_p - 1:
        t = rng.choice([c + "*", c + "*", ".*", c, "."]) if length + 2 <= n_p - 1 else rng.choice([c, "."])
        toks.append(t)
        length += len(t)
    toks.append(rng.choice([c, rng.choice(LOWER), "."]))
    return (s, "".join(toks))


def tests(rng):
    """LeetCode examples + edge cases + random cases (list of argument tuples)."""
    cases = [
        # LeetCode examples
        ("aa", "a"),
        ("aa", "a*"),
        ("ab", ".*"),
        # edge cases: minimal sizes
        ("a", "a"),
        ("a", "b"),
        ("a", "."),
        ("a", "a*"),
        ("a", "b*"),
        ("a", ".*"),
        ("a", "b*a"),
        ("a", "ab*"),
        ("a", "ab*c*"),
        ("a", "ab"),
        ("a", "ab*a"),
        ("b", "a*b*"),
        ("c", "a*b*"),
        # classic cases / typical bugs
        ("aab", "c*a*b"),
        ("mississippi", "mis*is*p*."),
        ("mississippi", "mis*is*ip*."),
        ("ab", ".*c"),
        ("ab", ".*c*"),
        ("ab", ".*.."),
        ("ab", ".*ab"),
        ("ab", "a.*b"),
        ("ab", "a"),
        ("abc", "abc."),
        ("abc", "a*b*c*"),
        ("aaa", "a*a"),
        ("aaa", "a*aa"),
        ("aaa", "a*aaaa"),
        ("aaa", "aaaa"),
        ("aaa", "a.a"),
        ("aaa", "ab*a*c*a"),
        ("aaca", "ab*a*c*a"),
        ("aab", "a*ab"),
        ("ab", "a*b*b"),
        ("aaab", "a*a*b"),
        ("bbbba", ".*a*a"),
        ("abcd", "d*"),
        ("a", ".*..a*"),
        ("ab", "c*a*b*"),
        ("aasdfasdfasdfasdfas", "aasdf.*asdf.*asdf.*s"),
        # max sizes
        ("a" * 20, "a" * 20),
        ("a" * 20, "a" * 19),
        ("a" * 20, "." * 20),
        ("a" * 19, "." * 20),
        ("a" * 20, "a*" * 10),
        ("a" * 20, ".*" * 10),
        ("ab" * 10, "a*b*" * 5),
        ("ab" * 10, ".*" * 9 + "b"),
        ("ab" * 10, ".*" * 9 + "a"),
        ("abcdefghijklmnopqrst", "abcdefghijklmnopqrst"),
        ("abcdefghijklmnopqrst", "abcdefghijklmnopqrs."),
        ("abcdefghijklmnopqrst", "abcdefghijklmnopqrsu"),
        ("zyxwvutsrqponmlkjihg", "z.*g"),
        ("a" * 19 + "b", "a*" * 9 + "c"),
        ("a" * 19 + "b", "a*" * 9 + "b"),
        ("a" * 20, "a*a*a*a*a*a*a*a*a*ab"),
        ("a" * 20, ".*.*.*.*.*.*.*.*.*.a"),
        ("a" * 20, ".*.*.*.*.*.*.*.*.*.b"),
        ("z", "a*b*c*d*e*f*g*h*i*j*"),
        ("j", "a*b*c*d*e*f*g*h*i*j*"),
    ]
    modes = ("match", "match", "near", "random")
    for _ in range(200):
        alpha = rng.choice(["a", "ab", "abc", LOWER])
        n_p = rng.choice([1, 2, rng.randint(3, 10), rng.randint(10, MAXLEN), MAXLEN])
        n_s = rng.choice([None, None, rng.randint(1, MAXLEN)])
        mode = rng.choice(modes)
        if mode == "random" and n_s is None:
            n_s = rng.randint(1, MAXLEN)
        cases.append(_case(rng, n_s, n_p, alpha, rng.uniform(0.2, 0.8), rng.uniform(0, 0.3), mode))
    for _ in range(20):
        cases.append(_adversarial(rng, rng.randint(1, MAXLEN), rng.randint(1, MAXLEN)))
    assert all(_valid(s, p) for s, p in cases)
    return cases


def bench(rng):
    """Large inputs at the constraint limits (list of argument tuples)."""
    # The DP always fills (|s|+1) x |p| cells, so every case uses |s| = |p| = 20; content
    # (star-heavy, matching vs. near-miss) only changes short-circuit paths.
    cases = []
    for k in range(6000):
        alpha = rng.choice(["a", "ab", "abc", LOWER])
        if k % 4 == 3:
            cases.append(_adversarial(rng))
        else:
            mode = ("match", "near", "random")[k % 4]
            cases.append(_case(rng, MAXLEN, MAXLEN, alpha, rng.uniform(0.4, 0.9), rng.uniform(0, 0.3), mode))
    assert all(_valid(s, p) for s, p in cases)
    return cases


@functools.cache
def reference(s, p):
    """Top-down memoized matcher (independent of the bottom-up solutions)."""
    @functools.cache
    def match(i, j):
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")
        if j + 1 < len(p) and p[j + 1] == "*":
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)

    return match(0, 0)
