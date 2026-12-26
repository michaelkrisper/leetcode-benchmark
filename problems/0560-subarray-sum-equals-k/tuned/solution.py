# @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sums = list(accumulate(nums, initial=0))
        span = max(sums) - min(sums)
        if abs(k) > span:
            return 0
        # at s + k: earlier prefix sums equal to s; negative sums count from the end of the list
        starts = [0] * (span + abs(k) + 1)
        res = 0
        for s in sums:
            res += starts[s]
            starts[s + k] += 1
        return res
