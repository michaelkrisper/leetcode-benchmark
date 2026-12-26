class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        # put every value 1..n at index value - 1
        for i in range(n):
            x = nums[i]
            while 0 < x <= n and nums[x - 1] != x:
                nums[i], nums[x - 1] = nums[x - 1], x
                x = nums[i]
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1
