# @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
# @out = lc.tree($)
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Tuple[List[int], List[int], List[int]]:
        n = len(nums) + 1
        vals, left, right = [0] * n, [0] * n, [0] * n
        first, size = [0] * n, [0] * n  # numbers of the subtree
        size[1] = n - 1
        for i in range(1, n):
            start = first[i]
            smaller = size[i] >> 1
            larger = size[i] - 1 - smaller
            vals[i] = nums[start + smaller]
            if smaller:
                j = i + 1
                left[i] = j
                first[j] = start
                size[j] = smaller
            if larger:
                j = i + 1 + smaller
                right[i] = j
                first[j] = start + smaller + 1
                size[j] = larger
        return vals, left, right
