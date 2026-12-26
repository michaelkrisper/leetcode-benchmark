class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = [0] * 128  # 1 + last index of each ASCII char = earliest valid window start
        start = best = 0
        for i, c in enumerate(s, 1):
            o = ord(c)
            if last[o] > start:
                start = last[o]
            last[o] = i
            if i - start > best:
                best = i - start
        return best
