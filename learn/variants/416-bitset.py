class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        sums = 1  # bit s: s is a sum of a subset
        for x in nums:
            sums |= sums << x
        return sums >> total // 2 & 1 == 1
