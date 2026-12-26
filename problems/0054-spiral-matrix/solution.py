class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        top, bottom, left, right = 0, len(matrix), 0, len(matrix[0])
        while top < bottom and left < right:
            for c in range(left, right):
                res.append(matrix[top][c])
            top += 1
            right -= 1
            for r in range(top, bottom):
                res.append(matrix[r][right])
            if top < bottom:
                bottom -= 1
                for c in range(right - 1, left - 1, -1):
                    res.append(matrix[bottom][c])
            if left < right:
                for r in range(bottom - 1, top - 1, -1):
                    res.append(matrix[r][left])
                left += 1
        return res
