"""208. Implement Trie (Prefix Tree) (Medium) - https://leetcode.com/problems/implement-trie-prefix-tree/

Constraints: 1 <= len(word), len(prefix) <= 2000, lowercase letters, at most 3e4 calls in total.
"""
import bisect

TITLE = "208. Implement Trie (Prefix Tree)"
SIGNATURE = "class Trie() { insert(word: string) -> void; search(word: string) -> bool; startsWith(prefix: string) -> bool }"

MAXCALLS = 3 * 10**4
MAXLEN = 2000
LOWER = "abcdefghijklmnopqrstuvwxyz"


def _word(rng, lo, hi, alpha):
    return "".join(rng.choices(alpha, k=rng.randint(lo, hi)))


def _case(rng, calls, lo, hi, alpha=LOWER, p_insert=0.4):
    """Queries are inserted words, prefixes of them, extensions of them or random words."""
    ops, args, words = ["Trie"], [[]], []
    for _ in range(calls):
        if not words or rng.random() < p_insert:
            op, w = "insert", _word(rng, lo, hi, alpha)
            words.append(w)
        else:
            op, w = rng.choice(("search", "startsWith")), rng.choice(words)
            kind = rng.randrange(4)
            if kind == 1:
                w = w[:rng.randint(1, len(w))]
            elif kind == 2:
                w = (w + rng.choice(alpha))[:MAXLEN]
            elif kind == 3:
                w = _word(rng, lo, hi, alpha)
        ops.append(op)
        args.append([w])
    return (ops, args)


def tests(rng):
    cases = [
        # LeetCode example
        (["Trie", "insert", "search", "search", "startsWith", "insert", "search"],
         [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]),
        # edge cases
        (["Trie", "search", "startsWith"], [[], ["a"], ["a"]]),
        (["Trie", "insert", "insert", "search", "startsWith", "search"], [[], ["z"], ["z"], ["z"], ["z"], ["zz"]]),
        (["Trie", "insert", "search", "startsWith", "search"],
         [[], ["a" * MAXLEN], ["a" * MAXLEN], ["a" * (MAXLEN - 1)], ["a" * (MAXLEN - 1)]]),
        _case(rng, 100, MAXLEN - 5, MAXLEN, "ab"),
        _case(rng, 5000, 1, 8),
    ]
    for _ in range(150):
        cases.append(_case(rng, rng.randint(1, 100), 1, rng.choice([2, 5, 20]), rng.choice(["ab", LOWER])))
    return cases


def bench(rng):
    # Max number of calls with words of usual length, plus few calls with words of max length.
    return [_case(rng, MAXCALLS - 1, 3, 10) for _ in range(2)] + [_case(rng, 200, MAXLEN, MAXLEN, p_insert=0.25)]


def reference(ops, args):
    """Sorted word list: words with a prefix follow directly at its insertion point."""
    words, out = [], [None]
    for op, (w,) in zip(ops[1:], args[1:]):
        i = bisect.bisect_left(words, w)
        found = i < len(words) and (words[i] == w if op != "startsWith" else words[i].startswith(w))
        if op == "insert":
            if not found:
                words.insert(i, w)
            found = None
        out.append(found)
    return out
