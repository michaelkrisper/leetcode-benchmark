# @algo Checks only lengths that improve the result for each end position, with reversed substrings instead of character by character
class Solution:
    def longestPalindrome(self, s: str) -> str:
        best, res = 1, s[0]
        for i, c in enumerate(s):
            lo = i - best - 1
            if lo >= 0 and s[lo] == c:
                part = s[lo:i + 1]
                if part == part[::-1]:
                    best, res = best + 2, part
                    continue
            if i >= best and s[lo + 1] == c:
                part = s[lo + 1:i + 1]
                if part == part[::-1]:
                    best, res = best + 1, part
        return res
