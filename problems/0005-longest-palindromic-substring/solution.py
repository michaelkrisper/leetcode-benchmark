class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        def expand(lo: int, hi: int) -> int:
            while lo >= 0 and hi < n and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            return hi - lo - 1

        start = best = 0
        for i in range(n):
            length = max(expand(i, i), expand(i, i + 1))
            if length > best:
                start = i - (length - 1) // 2
                best = length
        return s[start:start + best]
