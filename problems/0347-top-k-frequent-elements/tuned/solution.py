# @algo Counter table as a list instead of a Counter; only the frequencies are sorted
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [0] * 20001  # negative values count from the end of the list
        for x in nums:
            counts[x] += 1
        least = sorted(counts)[-k]
        return [x for x in range(-10000, 10001) if counts[x] >= least]
