# @algo All letter counters side by side in one big integer: the window moves with one addition and one comparison instead of two dictionary updates
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        m = len(p)
        width = m.bit_length()
        # all letter counters side by side in one integer, letters that are not in p count as an extra one
        unit = {c: 1 << width * k for k, c in enumerate(dict.fromkeys(p))}
        other = 1 << width * len(unit)
        steps = [unit.get(c, other) for c in s]
        wanted = sum([unit[c] for c in p])
        window = sum(steps[:m])
        res = [0] if window == wanted and m <= len(s) else []
        start = 0
        for new, old in zip(steps[m:], steps):
            window += new - old
            start += 1
            if window == wanted:
                res.append(start)
        return res
