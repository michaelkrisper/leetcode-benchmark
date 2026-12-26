# @algo str.find and str.rfind (C code) for the at most 26 letters instead of a loop over all characters
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        start = end = 0
        for c in dict.fromkeys(s):  # in the order of the first position
            i = s.find(c)
            if i > end:
                res.append(i - start)
                start = i
            last = s.rfind(c)
            if last > end:
                end = last
        res.append(len(s) - start)
        return res
