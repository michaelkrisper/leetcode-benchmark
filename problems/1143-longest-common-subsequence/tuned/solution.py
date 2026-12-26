# @algo Bit-parallel: one big integer computes a whole row at once with a single addition
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        match = dict.fromkeys(text2, 0)  # positions of each letter in text1
        for i, c in enumerate(text1):
            if c in match:
                match[c] |= 1 << i
        row = full = (1 << len(text1)) - 1  # bit i is 0 if the result grows with letter i of text1
        for c in text2:
            both = row & match[c]
            row = (row + both | row ^ both) & full
        return len(text1) - row.bit_count()
