# @algo Reachable positions and word lengths as bits of an integer: only pairs that fit are looked up in the set, short words first
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        lens = 0
        for k in set(map(len, wordDict)):
            lens |= 1 << k
        behind = 1  # bit k: s can be split up to k letters before the current end
        for end in range(1, len(s) + 1):
            behind <<= 1
            fits = lens & behind
            while fits:
                low = fits & -fits
                if s[end + 1 - low.bit_length():end] in words:
                    behind |= 1
                    break
                fits ^= low
        return behind & 1 == 1
