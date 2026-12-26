# @algo Remembers seen numbers in a bytearray instead of jumping through the array in cycles; needs some memory for that
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = bytearray(len(nums))
        for x in nums:
            if seen[x]:
                return x
            seen[x] = 1
