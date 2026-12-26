class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        queens = [0] * n

        def place(row: int, cols: int, diag: int, anti: int) -> None:
            if row == n:
                res.append(["." * c + "Q" + "." * (n - 1 - c) for c in queens])
                return
            taken = cols | diag | anti  # columns attacked in this row
            for c in range(n):
                bit = 1 << c
                if taken & bit:
                    continue
                queens[row] = c
                place(row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1)

        place(0, 0, 0, 0)
        return res
