class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # from the top right corner: left is smaller, down is larger
        r, c = 0, len(matrix[0]) - 1
        while r < len(matrix) and c >= 0:
            x = matrix[r][c]
            if x == target:
                return True
            if x > target:
                c -= 1
            else:
                r += 1
        return False
