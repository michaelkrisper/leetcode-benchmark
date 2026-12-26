class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = nums[0]
        hi = lo = 1  # largest and smallest product of a subarray ending here
        for x in nums:
            if x < 0:
                hi, lo = lo, hi
            hi = max(x, hi * x)
            lo = min(x, lo * x)
            if hi > best:
                best = hi
        return best
