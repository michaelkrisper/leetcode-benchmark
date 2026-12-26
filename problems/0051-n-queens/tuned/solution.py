# @algo Builds all boards row by row with list comprehensions instead of recursion; mirroring halves the search
# @out = [list(b) for b in $]
class Solution:
    def solveNQueens(self, n: int) -> List[Tuple[str, ...]]:
        rows = ["." * c + "Q" + "." * (n - 1 - c) for c in range(n)]
        choices = [(1 << c, (rows[c],)) for c in range(n)]
        # columns, both diagonals and rows of all boards so far; the other half are mirror images
        states = [(1 << c, 2 << c, 1 << c >> 1, (rows[c],)) for c in range((n + 1) // 2)]
        for _ in range(n - 1):
            states = [(cols | bit, (left | bit) << 1, (right | bit) >> 1, board + row)
                      for cols, left, right, board in states
                      for bit, row in choices
                      if not (cols | left | right) & bit]
        boards = [state[3] for state in states]
        mirror = dict(zip(rows, reversed(rows)))
        middle = rows[n // 2] if n % 2 else None
        return boards + [tuple([mirror[row] for row in board]) for board in boards if board[0] != middle]
