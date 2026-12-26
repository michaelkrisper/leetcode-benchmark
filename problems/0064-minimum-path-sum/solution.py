class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        cost = [0] + [10**9] * (n - 1)
        for row in grid:
            cost[0] += row[0]
            for j in range(1, n):
                above, left = cost[j], cost[j - 1]
                cost[j] = (above if above < left else left) + row[j]
        return cost[-1]
