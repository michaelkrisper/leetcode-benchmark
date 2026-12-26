# @algo Same as the normal solution: skipping blocks with max and sum was slower with the JIT
class Solution:
    def trap(self, height: List[int]) -> int:
        lo, hi = 0, len(height) - 1
        max_lo = max_hi = water = 0
        while lo < hi:
            left, right = height[lo], height[hi]
            if left < right:
                if left > max_lo:
                    max_lo = left
                else:
                    water += max_lo - left
                lo += 1
            else:
                if right > max_hi:
                    max_hi = right
                else:
                    water += max_hi - right
                hi -= 1
        return water
