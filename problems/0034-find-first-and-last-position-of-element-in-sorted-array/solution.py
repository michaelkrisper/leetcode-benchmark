class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        first = self.lowerBound(nums, target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, self.lowerBound(nums, target + 1) - 1]

    def lowerBound(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
