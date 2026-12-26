# @algo Counting instead of sorting: one pass into an array of 20001 counters
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        counts = [0] * 20001  # negative values count from the end of the list
        for x in nums:
            counts[x] += 1
        for x in range(10000, -10001, -1):
            k -= counts[x]
            if k <= 0:
                return x
