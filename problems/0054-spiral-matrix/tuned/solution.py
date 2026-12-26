# @algo Matrix as one flat list; each side of a ring is a slice with a step
# @in matrix = (sum($, []), len($[0]))
class Solution:
    def spiralOrder(self, matrix: Tuple[List[int], int]) -> List[int]:
        cells, cols = matrix
        first, last = 0, len(cells) - 1  # corners of the ring
        res = []
        while first <= last:
            right = first + last % cols - first % cols  # top right corner
            res += cells[first:right + 1]
            res += cells[right + cols:last + 1:cols]
            if last - first < cols or right == first:
                break
            left = first + (last - right)
            res += cells[left:last][::-1]
            res += cells[first + cols:left:cols][::-1]
            first += cols + 1
            last -= cols + 1
            if first % cols > last % cols:
                break
        return res
