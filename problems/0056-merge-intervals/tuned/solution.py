# @algo Remembers the furthest end per start in a list of all 10001 starts, no sorting
# @in intervals = list(map(tuple, $))
class Solution:
    def merge(self, intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        reach = [-1] * 10001  # furthest end of the intervals with this start
        for start, end in intervals:
            if end > reach[start]:
                reach[start] = end
        res = []
        first = last = -1
        for start, end in enumerate(reach):
            if end > last:  # neither none nor covered
                if start > last:
                    res.append((first, last))
                    first = start
                last = end
        res.append((first, last))
        return res[1:]
