# @algo Rebuilds the list from two slices (C code) instead of reversing it three times
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k %= len(nums)
        nums[:] = nums[len(nums) - k:] + nums[:len(nums) - k]
