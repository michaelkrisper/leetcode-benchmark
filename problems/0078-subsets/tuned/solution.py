# @algo itertools.combinations: the loops run in C, the result holds tuples instead of lists
# @out = [list(s) for s in $]
class Solution:
    def subsets(self, nums: List[int]) -> List[Tuple[int, ...]]:
        res = []
        for size in range(len(nums) + 1):
            res += itertools.combinations(nums, size)
        return res
