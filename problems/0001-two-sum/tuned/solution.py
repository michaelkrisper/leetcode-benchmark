# @algo Sets instead of a loop: finds the first target - x that is in the set of numbers, all in the C code of the interpreter
from operator import sub


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for b in filter(set(nums).__contains__, map(sub, repeat(target), nums)):
            i = nums.index(target - b)
            try:
                return [i, nums.index(b, i + 1)]
            except ValueError:  # b is the same element, target / 2
                pass
        return []
