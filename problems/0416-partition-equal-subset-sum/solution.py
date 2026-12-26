class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        half = total // 2
        possible = [False] * (half + 1)  # sums of subsets of the numbers so far
        possible[0] = True
        for x in nums:
            for s in range(half, x - 1, -1):
                if possible[s - x]:
                    possible[s] = True
        return possible[half]
