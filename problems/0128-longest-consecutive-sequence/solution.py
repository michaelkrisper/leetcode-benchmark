class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        best = 0
        for x in seen:
            if x - 1 in seen:  # not the start of a run
                continue
            end = x + 1
            while end in seen:
                end += 1
            best = max(best, end - x)
        return best
