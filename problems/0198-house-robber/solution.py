class Solution:
    def rob(self, nums: List[int]) -> int:
        prev = cur = 0  # best loot without and with the last house considered
        for x in nums:
            prev, cur = cur, max(cur, prev + x)
        return cur
