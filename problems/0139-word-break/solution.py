class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        longest = max(map(len, wordDict))
        ok = [False] * (len(s) + 1)  # ok[i]: the first i letters can be split
        ok[0] = True
        for i in range(1, len(s) + 1):
            for k in range(1, min(i, longest) + 1):
                if ok[i - k] and s[i - k:i] in words:
                    ok[i] = True
                    break
        return ok[-1]
