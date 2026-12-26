# @algo The whole grid as one big integer: a minute is four shifts instead of a queue
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = rotten = 0  # 11 bits per row, the last one stays empty
        for row in grid:
            text = "0" + "".join(map(str, row))
            fresh = fresh << 11 | int(text.replace("2", "0"), 2)
            rotten = rotten << 11 | int(text.replace("1", "0").replace("2", "1"), 2)
        minutes = 0
        while True:
            rotten = (rotten << 1 | rotten >> 1 | rotten << 11 | rotten >> 11) & fresh
            if not rotten:
                return -1 if fresh else minutes
            fresh ^= rotten
            minutes += 1
