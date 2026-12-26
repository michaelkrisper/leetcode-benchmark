"""234. Palindrome Linked List (Easy) - https://leetcode.com/problems/palindrome-linked-list/

Constraints: 1 <= n <= 1e5, 0 <= Node.val <= 9.
"""
TITLE = "234. Palindrome Linked List"
SIGNATURE = "isPalindrome(head: ListNode) -> bool"

MAXN = 10**5


def _palindrome(rng, n, top=9):
    half = [rng.randint(0, top) for _ in range((n + 1) // 2)]
    return half + half[:n // 2][::-1]


def _break(rng, vals, i):
    vals = list(vals)
    vals[i] = rng.choice([x for x in range(10) if x != vals[i]])
    return vals


def tests(rng):
    cases = [
        # LeetCode examples
        [1, 2, 2, 1],
        [1, 2],
        # edge cases
        [0],
        [5, 5],
        [1, 2, 1],
        [1, 2, 3],
        [1, 1, 2, 1],
        [1, 0, 0],
        [1, 2, 3, 3, 2, 1],
        [1, 2, 3, 2, 3, 1],
        [0] * MAXN,
        _palindrome(rng, MAXN),
        _palindrome(rng, MAXN - 1),
        _break(rng, _palindrome(rng, MAXN), MAXN // 2),
        _break(rng, _palindrome(rng, MAXN), MAXN - 1),
    ]
    for _ in range(300):
        n = rng.randint(1, rng.choice([6, 50, 500]))
        p = _palindrome(rng, n, rng.choice([1, 9]))
        cases.append(p if rng.random() < 0.5 else _break(rng, p, rng.randrange(n)))
    return [(c,) for c in cases]


def bench(rng):
    # Palindromes, every fifth one broken in the middle, i.e. at the very end of the comparison.
    cases = []
    for k in range(15):
        p = _palindrome(rng, MAXN)
        cases.append((_break(rng, p, MAXN // 2) if k % 5 == 4 else p,))
    return cases


def reference(head):
    return head == head[::-1]
