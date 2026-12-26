class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]  # values by frequency
        for x, count in Counter(nums).items():
            buckets[count].append(x)
        res = []
        for count in range(len(nums), 0, -1):
            res += buckets[count]
            if len(res) >= k:
                break
        return res
