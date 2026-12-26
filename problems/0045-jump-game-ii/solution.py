class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = end = farthest = 0
        for i in range(len(nums) - 1):
            reach = i + nums[i]
            if reach > farthest:
                farthest = reach
            if i == end:  # everything reachable with the current number of jumps is seen
                jumps += 1
                end = farthest
        return jumps
