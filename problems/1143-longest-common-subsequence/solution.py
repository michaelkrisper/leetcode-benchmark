class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        row = [0] * (len(text2) + 1)  # row[j]: result for the current prefix of text1 and text2[:j]
        for a in text1:
            diag = 0
            for j, b in enumerate(text2, 1):
                up = row[j]
                if a == b:
                    row[j] = diag + 1
                elif row[j - 1] > up:
                    row[j] = row[j - 1]
                diag = up
        return row[-1]
