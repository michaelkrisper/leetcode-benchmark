class Solution:
    def numSquares(self, n: int) -> int:
        squares = [j * j for j in range(1, math.isqrt(n) + 1)]
        count = [0] * (n + 1)
        for i in range(1, n + 1):
            best = i
            for sq in squares:
                if sq > i:
                    break
                if count[i - sq] < best:
                    best = count[i - sq]
            count[i] = best + 1
        return count[n]
