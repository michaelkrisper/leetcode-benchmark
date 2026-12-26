# @algo Binomial coefficient (math.comb) instead of a table: number of paths = (m+n-2 choose m-1)
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return math.comb(m + n - 2, m - 1)
