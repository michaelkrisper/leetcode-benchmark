class Solution:
    def maxArea(self, height: List[int]) -> int:
        lo, hi = 0, len(height) - 1
        best = 0
        while lo < hi:
            left, right = height[lo], height[hi]
            h = left if left < right else right
            area = h * (hi - lo)
            if area > best:
                best = area
            while lo < hi and height[lo] <= h:
                lo += 1
            while lo < hi and height[hi] <= h:
                hi -= 1
        return best
