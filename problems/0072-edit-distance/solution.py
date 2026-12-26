class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word2)
        row = list(range(n + 1))  # distances from the current prefix of word1 to all prefixes of word2
        for i, a in enumerate(word1, 1):
            diag = row[0]
            row[0] = left = i
            for j in range(1, n + 1):
                above = row[j]
                if a != word2[j - 1]:
                    if above < diag:
                        diag = above
                    if left < diag:
                        diag = left
                    diag += 1
                row[j] = left = diag
                diag = above
        return row[n]
