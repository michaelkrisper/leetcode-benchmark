# @algo Same as the normal solution: every alternative tried was slower with the JIT
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = nums[0]
        cur = 0
        for x in nums:
            cur = cur + x if cur > 0 else x
            if cur > best:
                best = cur
        return best
