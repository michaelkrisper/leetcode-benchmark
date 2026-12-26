"""79. Word Search (Medium) - https://leetcode.com/problems/word-search/

Constraints: 1 <= m, n <= 6, 1 <= len(word) <= 15, upper- and lowercase letters.
"""
import functools

TITLE = "79. Word Search"
SIGNATURE = "exist(board: char[][], word: string) -> bool"

MAXN = 6
MAXLEN = 15


def _board(rng, m, n, alpha):
    return [[rng.choice(alpha) for _ in range(n)] for _ in range(m)]


def _walk(rng, board, length):
    """Letters along a random path without repeated cells (shorter if it gets stuck)."""
    m, n = len(board), len(board[0])
    r, c = rng.randrange(m), rng.randrange(n)
    seen = [(r, c)]
    while len(seen) < length:
        free = [(r + dr, c + dc) for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0))
                if 0 <= r + dr < m and 0 <= c + dc < n and (r + dr, c + dc) not in seen]
        if not free:
            break
        r, c = rng.choice(free)
        seen.append((r, c))
    return "".join(board[r][c] for r, c in seen)


def tests(rng):
    example = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    cases = [
        # LeetCode examples
        (example, "ABCCED"),
        (example, "SEE"),
        (example, "ABCB"),
        # edge cases
        ([["a"]], "a"),
        ([["a"]], "b"),
        ([["a"]], "A"),
        ([["a"]], "aa"),
        ([["a", "b"]], "ba"),
        ([["a"], ["b"]], "ba"),
        ([["a", "b"], ["c", "d"]], "abcd"),
        ([["a", "b"], ["c", "d"]], "acdb"),
        ([["a", "a"]], "aaa"),
        ([["a", "a", "a"], ["a", "a", "a"]], "aaaaaa"),
        ([["A"] * MAXN for _ in range(MAXN)], "A" * MAXLEN),
        ([["A"] * 3 for _ in range(3)], "A" * 10),
    ]
    for _ in range(300):
        board = _board(rng, rng.randint(1, MAXN), rng.randint(1, MAXN), rng.choice(["ab", "abc", "ABCdef"]))
        word = _walk(rng, board, rng.randint(1, MAXLEN))
        if rng.random() < 0.5:
            i = rng.randrange(len(word))
            word = word[:i] + rng.choice("abcABC") + word[i + 1:]
        cases.append((board, word))
    return cases


def bench(rng):
    # The word follows a real path, but its last letter is not on the board: every partial match
    # is explored and there is no early exit. Two letters keep the search deep but bounded.
    cases = []
    while len(cases) < 150:
        board = _board(rng, MAXN, MAXN, "AB")
        word = _walk(rng, board, MAXLEN)
        if len(word) == MAXLEN:
            cases.append((board, word[:-1] + "C"))
    return cases


@functools.cache
def _exists(rows, word):
    """Letter by letter: all (cell, visited cells) states that spell the prefix."""
    m, n = len(rows), len(rows[0])
    states = {(r * n + c, 1 << r * n + c) for r in range(m) for c in range(n) if rows[r][c] == word[0]}
    for letter in word[1:]:
        following = set()
        for cell, seen in states:
            r, c = divmod(cell, n)
            for r2, c2 in ((r, c + 1), (r, c - 1), (r + 1, c), (r - 1, c)):
                if 0 <= r2 < m and 0 <= c2 < n and rows[r2][c2] == letter and not seen >> r2 * n + c2 & 1:
                    following.add((r2 * n + c2, seen | 1 << r2 * n + c2))
        states = following
    return bool(states)


def reference(board, word):
    return _exists(tuple("".join(row) for row in board), word)
