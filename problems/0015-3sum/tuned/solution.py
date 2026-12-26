# @algo Remembers existing values in a bytearray: one lookup per pair (a, b) instead of two pointers
# @out = [list(t) for t in $]
class Solution:
    def threeSum(self, nums: List[int]) -> List[Tuple[int, int, int]]:
        count = Counter(nums)
        vals = sorted(count)
        exists = bytearray(2 * 10**5 + 1)  # negative values are indexed from the end
        for v in vals:
            exists[v] = 1
        res = [(0, 0, 0)] if count[0] > 2 else []
        top = vals[-1]
        for i, a in enumerate(vals):
            if a >= 0:
                break
            if count[a] > 1 and -2 * a in count:
                res.append((a, a, -2 * a))
            if a % 2 == 0 and count[-a // 2] > 1:
                res.append((a, -a // 2, -a // 2))
            # a < b < c <= top with c = -a - b
            start = max(i + 1, bisect.bisect_left(vals, -a - top))
            end = bisect.bisect_left(vals, -a / 2)
            for b in vals[start:end]:
                if exists[-a - b]:
                    res.append((a, b, -a - b))
        return res
