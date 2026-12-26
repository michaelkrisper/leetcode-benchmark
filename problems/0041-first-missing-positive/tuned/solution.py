# @algo Ticks off existing numbers in a bytearray instead of moving them around; bytearray.index (C code) finds the first gap
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        seen = bytearray(n + 2)
        for x in nums:
            if 0 < x <= n:
                seen[x] = 1
        return seen.index(0, 1)
