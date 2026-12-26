# @algo Bit-parallel (Myers): one big integer computes a whole column at once
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        if not m:
            return len(word2)
        match = dict.fromkeys(word2, 0)  # positions of each letter in word1
        for i, c in enumerate(word1):
            if c in match:
                match[c] |= 1 << i
        full, top, dist = (1 << m) - 1, 1 << m - 1, m
        up, down = full, 0  # cells one more or one less than the cell above
        for c in word2:
            eq = match[c]
            diag = eq | down
            same = (eq & up) + up ^ up | eq
            right = down | full & ~(same | up)  # cells one more or less than their left neighbor
            left = up & same
            if right & top:
                dist += 1
            elif left & top:
                dist -= 1
            right = right << 1 | 1
            up = left << 1 & full | full & ~(diag | right)
            down = right & diag
        return dist
