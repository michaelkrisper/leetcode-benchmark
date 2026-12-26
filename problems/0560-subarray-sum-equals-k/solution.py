class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts = {0: 1}  # how often each prefix sum occurred
        total = res = 0
        for x in nums:
            total += x
            res += counts.get(total - k, 0)
            counts[total] = counts.get(total, 0) + 1
        return res
