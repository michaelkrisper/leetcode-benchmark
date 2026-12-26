# @algo itertools.permutations: the loops run in C, the result holds tuples instead of lists
# @out = [list(p) for p in $]
class Solution:
    def permute(self, nums: List[int]) -> List[Tuple[int, ...]]:
        return list(itertools.permutations(nums))
