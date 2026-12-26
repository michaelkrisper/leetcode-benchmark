class Solution:
    def decodeString(self, s: str) -> str:
        out = ""
        open_groups = []  # (start in out, repeat count)
        count = 0
        for c in s:
            if c.isdigit():
                count = 10 * count + int(c)
            elif c == "[":
                open_groups.append((len(out), count))
                count = 0
            elif c == "]":
                start, times = open_groups.pop()
                out = out[:start] + out[start:] * times
            else:
                out += c
        return out
