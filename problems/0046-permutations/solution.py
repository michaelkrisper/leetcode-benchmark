class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []

        def place(pos: int) -> None:
            if pos == n:
                res.append(nums[:])
                return
            for i in range(pos, n):
                nums[pos], nums[i] = nums[i], nums[pos]
                place(pos + 1)
                nums[pos], nums[i] = nums[i], nums[pos]

        place(0)
        return res
