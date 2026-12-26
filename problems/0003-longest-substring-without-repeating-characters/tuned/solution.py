# @algo One pass over bytes with a list instead of a dict; it only computes at a repetition
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = [0] * 128  # 1 + last index of each letter = earliest start of the window
        start = best = 0
        i = 0
        for c in s.encode():
            i += 1
            if last[c] > start:
                if i - 1 - start > best:
                    best = i - 1 - start
                start = last[c]
            last[c] = i
        return max(best, i - start)
