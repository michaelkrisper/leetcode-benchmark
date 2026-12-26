# @algo Two simple passes from both ends instead of a minimum and a maximum for every number
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = nums[0]
        for side in nums, reversed(nums):
            product = 1  # since the last zero
            for x in side:
                product *= x
                if product > best:
                    best = product
                if not product:
                    product = 1
        return best
