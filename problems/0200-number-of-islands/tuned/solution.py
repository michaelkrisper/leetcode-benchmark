# @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # one byte per cell in a single large integer, with water between the rows
        below = len(grid[0]) + 1
        text = "0".join(map("".join, grid)).encode()
        size = len(text)
        land = int.from_bytes(text, "little") & int.from_bytes(b"\1" * size, "little")
        first = land & ~(land << 8)  # leftmost cell of each strip
        touch = land & land >> 8 * below
        touch &= ~(touch << 8)  # leftmost cell of each contact between two strips
        strip = list(accumulate(first.to_bytes(size, "little")))
        parent = list(range(strip[-1] + 1))
        islands = strip[-1]
        for x, y in compress(zip(strip, strip[below:]), touch.to_bytes(size, "little")):
            while (up := parent[x]) != x:
                parent[x] = x = parent[up]
            while (up := parent[y]) != y:
                parent[y] = y = parent[up]
            if x != y:
                islands -= 1
                parent[y] = x
        return islands
