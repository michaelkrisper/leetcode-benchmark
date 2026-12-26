class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        last = len(word) - 1

        def search(r: int, c: int, k: int) -> bool:
            if not (0 <= r < m and 0 <= c < n) or board[r][c] != word[k]:
                return False
            if k == last:
                return True
            board[r][c] = "#"  # visited
            found = (search(r, c + 1, k + 1) or search(r, c - 1, k + 1)
                     or search(r + 1, c, k + 1) or search(r - 1, c, k + 1))
            board[r][c] = word[k]
            return found

        return any(search(r, c, 0) for r in range(m) for c in range(n))
