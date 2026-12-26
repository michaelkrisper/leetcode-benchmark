class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        need = Counter(p)  # letters of p minus letters in the window
        missing = m = len(p)
        res = []
        for i, c in enumerate(s):
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            if i >= m:
                old = s[i - m]
                need[old] += 1
                if need[old] > 0:
                    missing += 1
            if missing == 0:
                res.append(i - m + 1)
        return res
