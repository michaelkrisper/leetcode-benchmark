class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        start, best = 0, len(s) + 1
        left = 0
        for right, c in enumerate(s, 1):
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            while missing == 0:
                if right - left < best:
                    start, best = left, right - left
                d = s[left]
                need[d] += 1
                if need[d] > 0:
                    missing += 1
                left += 1
        return s[start:start + best] if best <= len(s) else ""
