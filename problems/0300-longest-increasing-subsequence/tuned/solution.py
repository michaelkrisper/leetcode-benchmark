# @algo bisect_left does the binary search in C
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []  # tails[k]: smallest end of an increasing subsequence of length k + 1
        for x in nums:
            at = bisect.bisect_left(tails, x)
            if at == len(tails):
                tails.append(x)
            else:
                tails[at] = x
        return len(tails)
