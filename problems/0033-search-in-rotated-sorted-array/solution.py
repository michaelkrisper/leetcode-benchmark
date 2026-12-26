class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            x = nums[mid]
            if x == target:
                return mid
            if nums[lo] <= x:  # left part is sorted
                if nums[lo] <= target < x:
                    hi = mid
                else:
                    lo = mid + 1
            elif x < target <= nums[hi - 1]:
                lo = mid + 1
            else:
                hi = mid
        return -1
