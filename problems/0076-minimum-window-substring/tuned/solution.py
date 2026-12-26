# @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks; bytes and a list of counters instead of a Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = [0] * 128  # letters of t minus letters in the window
        for c in t.encode():
            need[c] += 1
        missing = len(t)
        n = len(s)
        start = left = 0
        best = n + 1
        text = s.encode()
        right = 0
        for c in text:
            right += 1
            count = need[c]
            need[c] = count - 1
            if count > 0:
                missing -= 1
            if right - left >= best:
                c = text[left]
                left += 1
                count = need[c]
                need[c] = count + 1
                if count >= 0:
                    missing += 1
            while not missing:
                best = right - left
                start = left
                c = text[left]
                left += 1
                need[c] += 1
                if need[c] > 0:
                    missing = 1
        return s[start:start + best] if best <= n else ""
