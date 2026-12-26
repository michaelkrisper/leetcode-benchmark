# @algo Van Herk: maxima per block of length k from the left and the right with list comprehensions; narrow windows by doubling
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if k < 16:  # double the width of the windows
            width = 1
            while width < k:
                step = min(width, k - width)
                nums = [x if x > y else y for x, y in zip(nums, nums[step:])]
                width += step
            return nums
        left, right = [], []  # maximum of the block of length k up to here / from here on
        for i in range(0, len(nums), k):
            block = nums[i:i + k]
            m = -math.inf
            left += [m := x if x > m else m for x in block]
            m = -math.inf
            block.reverse()
            part = [m := x if x > m else m for x in block]
            part.reverse()
            right += part
        return [x if x > y else y for x, y in zip(right, left[k - 1:])]
