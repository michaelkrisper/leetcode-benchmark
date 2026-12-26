class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        path = []

        def extend(start: int) -> None:
            res.append(path[:])
            for i in range(start, n):
                path.append(nums[i])
                extend(i + 1)
                path.pop()

        extend(0)
        return res
