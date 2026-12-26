class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]  # values by frequency
        counts = [0] * 20001  # negative values count from the end of the list
        for x in nums:
            counts[x] += 1
        for x in range(-10000, 10001):
            buckets[counts[x]].append(x)
        res = []
        for count in range(len(nums), 0, -1):
            res += buckets[count]
            if len(res) >= k:
                break
        return res
