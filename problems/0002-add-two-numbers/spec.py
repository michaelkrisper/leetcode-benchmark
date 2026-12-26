"""2. Add Two Numbers (Medium) - https://leetcode.com/problems/add-two-numbers/

Constraints: 1 <= len(l1), len(l2) <= 100, 0 <= Node.val <= 9, digits in reverse order,
no leading zeros except the number 0 itself.
"""
TITLE = "2. Add Two Numbers"
SIGNATURE = "addTwoNumbers(l1: ListNode, l2: ListNode) -> ListNode"

MAXN = 100


def _num(rng, n):
    """Random n-digit number (reverse order), most significant digit non-zero unless n == 1."""
    return [rng.randint(0, 9) for _ in range(n - 1)] + [rng.randint(1 if n > 1 else 0, 9)]


def _carry_chain(rng, n1, n2):
    """Digit sums >= 9 everywhere and 9s past the shorter list: the first carry runs to the end."""
    m = min(n1, n2)
    a = [rng.randint(0, 9) for _ in range(m)]
    b = [rng.randint(9 - x, 9) for x in a]
    a[0], b[0] = 9, max(b[0], 1)
    (a if n1 >= n2 else b).extend([9] * (max(n1, n2) - m))
    for x in (a, b):
        if len(x) > 1 and x[-1] == 0:
            x[-1] = 9
    return (a, b) if rng.random() < 0.5 else (b, a)


def tests(rng):
    nines = [9] * MAXN
    cases = [
        # LeetCode examples
        ([2, 4, 3], [5, 6, 4]),
        ([0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
        # edge cases
        ([5], [5]),
        ([1], [9]),
        ([0], [7, 3]),
        ([7, 3], [0]),
        ([0], nines),
        (nines, [1]),
        ([1], nines),
        (nines, nines),
        ([0] * (MAXN - 1) + [1], [0] * (MAXN - 1) + [1]),
        ([0] * (MAXN - 1) + [5], [0] * (MAXN - 1) + [5]),
        ([1] * MAXN, [8] * MAXN),
        ([1] * MAXN, [8] * (MAXN - 1) + [9]),
        ([9] * 50 + [1], [1]),
        ([2, 4, 9], [5, 6, 4, 9]),
        ([3, 7], [9, 2]),
        ([1, 8], [0]),
    ]
    for _ in range(200):
        n1 = rng.choice([1, 2, rng.randint(3, 20), rng.randint(20, MAXN), MAXN])
        n2 = rng.choice([1, n1, rng.randint(1, MAXN)])
        if rng.random() < 0.25:
            cases.append(_carry_chain(rng, n1, n2))
        else:
            cases.append((_num(rng, n1), _num(rng, n2)))
    return cases


def bench(rng):
    # ~100 digit steps per case is tiny, so use many cases (Python: ~0.4 s solve time per rep).
    # Mostly both lists near max length, some full carry chains (incl. 99...9 + 1-style).
    cases = []
    for k in range(10000):
        r = k % 10
        if r < 7:
            cases.append((_num(rng, rng.randint(90, MAXN)), _num(rng, rng.randint(90, MAXN))))
        elif r < 9:
            cases.append(_carry_chain(rng, rng.randint(90, MAXN), rng.randint(90, MAXN)))
        else:
            cases.append(_carry_chain(rng, MAXN, rng.randint(1, 10)))
    return cases


def _to_int(digits):
    return int("".join(map(str, reversed(digits))))


def reference(l1, l2):
    return [int(c) for c in reversed(str(_to_int(l1) + _to_int(l2)))]
