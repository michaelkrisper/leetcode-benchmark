class Solution:
    def maxArea(self, height: List[int]) -> int:
        lo, hi = 0, len(height) - 1
        best = 0
        while lo < hi:
            left, right = height[lo], height[hi]
            if left < right:
                area = left * (hi - lo)
                lo += 1
            else:
                area = right * (hi - lo)
                hi -= 1
            if area > best:
                best = area
        return best
