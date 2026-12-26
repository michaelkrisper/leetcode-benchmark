# @algo Splits the input at the brackets with split instead of reading it character by character in Python
class Solution:
    def decodeString(self, s: str) -> str:
        out, open_groups = "", []  # (text before the group, repeat count)
        *groups, tail = s.split("]")
        for part in groups:
            *heads, text = part.split("[")
            for head in heads:
                letters = head.rstrip("0123456789")
                open_groups.append((out + letters, int(head[len(letters):])))
                out = ""
            before, times = open_groups.pop()
            out = before + (out + text) * times
        return out + tail
