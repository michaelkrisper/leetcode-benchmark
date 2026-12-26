# @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
# @in root = lc.flat($)
class Solution:
    def diameterOfBinaryTree(self, root: Tuple[List[int], List[int], List[int]]) -> int:
        _, lefts, rights = root
        height = [0] * len(lefts)  # height[0] = 0: no node
        best = 0
        for i in range(len(lefts) - 1, 0, -1):
            left = height[lefts[i]]
            right = height[rights[i]]
            height[i] = (left if left > right else right) + 1
            if left + right > best:
                best = left + right
        return best
