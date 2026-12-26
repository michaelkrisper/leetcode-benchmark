# @algo The most common element of a small sample is almost certainly the answer, list.count (C code) checks it
import random


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        x = Counter(nums[::50]).most_common(1)[0][0]
        while nums.count(x) <= len(nums) // 2:
            x = random.choice(nums)
        return x
