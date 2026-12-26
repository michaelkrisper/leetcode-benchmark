class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        lo, i, hi = 0, 0, len(nums)  # zeros before lo, twos from hi on
        while i < hi:
            x = nums[i]
            if x == 0:
                nums[i] = nums[lo]
                nums[lo] = 0
                lo += 1
                i += 1
            elif x == 2:
                hi -= 1
                nums[i] = nums[hi]
                nums[hi] = 2
            else:
                i += 1
