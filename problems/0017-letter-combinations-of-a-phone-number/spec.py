"""17. Letter Combinations of a Phone Number (Medium) - https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Constraints: 0 <= len(digits) <= 4, digits in '2'..'9'; empty input gives an empty list.
Any order of the combinations is accepted.
"""
import itertools

TITLE = "17. Letter Combinations of a Phone Number"
SIGNATURE = "letterCombinations(digits: string) -> list<string>"

KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def _all(n):
    return ["".join(p) for p in itertools.product(KEYS, repeat=n)]


def tests(rng):
    # LeetCode examples, every input up to length 3, a sample of length 4
    cases = ["23", "", "2"] + _all(1) + _all(2) + _all(3)
    cases += ["2222", "7777", "9999", "7979", "2345", "6789"] + rng.sample(_all(4), 100)
    return [(d,) for d in cases]


def bench(rng):
    # Every 4-digit input once (81 to 256 combinations each).
    cases = _all(4)
    rng.shuffle(cases)
    return [(d,) for d in cases]


def check(args, got):
    digits = args[0]
    want = sorted(map("".join, itertools.product(*(KEYS[d] for d in digits)))) if digits else []
    if not (isinstance(got, list) and all(isinstance(s, str) for s in got)):
        return "expected a list of strings"
    return sorted(got) == want or f"expected {len(want)} combinations {want[:5]}..."
