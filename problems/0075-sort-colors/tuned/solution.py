# @algo Counts the values with list.count (C code) and refills the list instead of swapping elements
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        zeros, ones = nums.count(0), nums.count(1)
        nums[:] = [0] * zeros + [1] * ones + [2] * (len(nums) - zeros - ones)
