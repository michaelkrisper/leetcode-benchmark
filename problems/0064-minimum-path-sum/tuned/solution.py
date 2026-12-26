# @algo Computes two rows in one loop: half as many iterations and list accesses
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        inf = 1 << 30
        best = [0] + [inf] * (len(grid[0]) - 1)  # cheapest path to each cell of the row above
        if len(grid) % 2:
            best = list(itertools.accumulate(grid[0]))
        for r in range(len(grid) % 2, len(grid), 2):
            a = b = inf
            i = 0
            for x, y in zip(grid[r], grid[r + 1]):
                top = best[i]
                a = (a if a < top else top) + x
                b = (b if b < a else a) + y
                best[i] = b
                i += 1
        return best[-1]
