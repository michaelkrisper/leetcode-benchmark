"""394. Decode String (Medium) - https://leetcode.com/problems/decode-string/

Constraints: 1 <= len(s) <= 30, lowercase letters, digits and square brackets, repeat counts 1..300,
len(output) <= 1e5.
"""
import re

TITLE = "394. Decode String"
SIGNATURE = "decodeString(s: string) -> string"

MAXLEN = 30
MAXOUT = 10**5
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _expr(rng, length, top, depth=0):
    """Random valid expression of at most 'length' characters."""
    out = ""
    while len(out) < length and rng.random() < 0.85:
        room = length - len(out)
        k = str(rng.randint(1, top))
        if room >= len(k) + 3 and rng.random() < 0.6:
            out += f"{k}[{_expr(rng, room - len(k) - 2, top, depth + 1)}]"
        else:
            out += "".join(rng.choice(LOWER) for _ in range(rng.randint(1, min(4, room))))
    return out or rng.choice(LOWER)


def _case(rng, length, top, least=1):
    while True:
        s = _expr(rng, length, top)
        if least <= len(reference(s, MAXOUT + 1)) <= MAXOUT:
            return s


def tests(rng):
    cases = [
        # LeetCode examples
        "3[a]2[bc]",
        "3[a2[c]]",
        "2[abc]3[cd]ef",
        # edge cases
        "a",
        "1[a]",
        "10[a]",
        "300[z]",
        "abc3[cd]xyz",
        "100[leetcode]",
        "2[2[2[2[2[2[2[2[2[b]]]]]]]]]",
        "3[z]2[2[y]pq4[2[jk]e1[f]]]ef",
        "2[a3[b]c]",
        "x2[y]z",
        "300[300[a]]",
        "10[10[10[10[10[a]]]]]",
    ]
    cases += [_case(rng, rng.randint(1, MAXLEN), rng.choice([3, 12, 300])) for _ in range(300)]
    return [(s,) for s in cases]


def bench(rng):
    # Inputs are tiny, the work is copying: outputs of 1e4 to 1e5 characters.
    return [(_case(rng, MAXLEN, 40, 10**4),) for _ in range(300)]


def reference(s, limit=None):
    """Expand innermost brackets until none is left."""
    while "[" in s:
        s = re.sub(r"(\d+)\[([a-z]*)\]", lambda m: m[2] * int(m[1]), s)
        if limit and len(s) > 10 * limit:
            break
    return s
