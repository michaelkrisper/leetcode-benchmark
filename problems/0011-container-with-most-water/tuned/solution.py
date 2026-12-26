# @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area
class Solution:
    def maxArea(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        best = 0
        while l < r:
            left = height[l]
            right = height[r]
            if left < right:
                if left * (r - l) > best:
                    best = left * (r - l)
                l += 1
                while height[l] <= left:
                    l += 1
            else:
                if right * (r - l) > best:
                    best = right * (r - l)
                r -= 1
                while height[r] <= right and l < r:
                    r -= 1
        return best
