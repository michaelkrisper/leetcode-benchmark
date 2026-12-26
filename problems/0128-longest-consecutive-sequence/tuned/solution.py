# @algo First checks whether the end of a longer sequence exists at all; this skips almost all start values
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        best = 0
        for x in seen:
            if x + best in seen and x - 1 not in seen:
                end = x + 1
                while end in seen:
                    end += 1
                if end - x > best:
                    best = end - x
        return best
