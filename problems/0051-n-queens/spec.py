"""51. N-Queens (Hard) - https://leetcode.com/problems/n-queens/

Constraints: 1 <= n <= 9. Any order of the boards is accepted.
"""
TITLE = "51. N-Queens"
SIGNATURE = "solveNQueens(n: int) -> list<list<string>>"

COUNTS = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92, 9: 352}  # OEIS A000170


def tests(rng):
    return [(n,) for n in (4, 1, 2, 3, 5, 6, 7, 8, 9)]


def bench(rng):
    # Only 9 inputs exist; repeat the largest one (352 boards).
    return [(9,)] * 10


def check(args, got):
    """Distinct valid boards of the known number are all boards."""
    n = args[0]
    if not (isinstance(got, list) and all(isinstance(b, list) and all(isinstance(r, str) for r in b) for b in got)):
        return "expected a list of string lists"
    for board in got:
        if len(board) != n or any(sorted(row) != ["."] * (n - 1) + ["Q"] for row in board):
            return f"malformed board {board}"
        cols = [row.index("Q") for row in board]
        if any(len({c + k * r for r, c in enumerate(cols)}) != n for k in (-1, 0, 1)):
            return f"queens attack each other: {board}"
    if len({tuple(b) for b in got}) != len(got):
        return "duplicate boards"
    return len(got) == COUNTS[n] or f"expected {COUNTS[n]} boards"
