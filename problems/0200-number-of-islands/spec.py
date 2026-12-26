"""200. Number of Islands (Medium) - https://leetcode.com/problems/number-of-islands/

Constraints: 1 <= m, n <= 300, grid[i][j] is '0' or '1'.
"""
TITLE = "200. Number of Islands"
SIGNATURE = "numIslands(grid: char[][]) -> int"

MAXN = 300


def _grid(rng, m, n, p_land):
    return [["1" if rng.random() < p_land else "0" for _ in range(n)] for _ in range(m)]


def tests(rng):
    cases = [
        # LeetCode examples
        ["11110", "11010", "11000", "00000"],
        ["11000", "11000", "00100", "00011"],
        # edge cases
        ["0"],
        ["1"],
        ["10101"],
        ["1", "0", "1"],
        ["10", "01"],
        ["01", "10"],
        ["111", "101", "111"],
        ["11111", "00001", "11101", "10001", "11111"],
        ["1" * MAXN] * MAXN,
        ["0" * MAXN] * MAXN,
        ["10" * (MAXN // 2), "01" * (MAXN // 2)] * (MAXN // 2),
        ["1" * MAXN, "0" * (MAXN - 1) + "1", "1" * MAXN, "1" + "0" * (MAXN - 1)] * (MAXN // 4),  # one long snake
    ]
    cases = [[list(row) for row in g] for g in cases]
    for _ in range(250):
        cases.append(_grid(rng, rng.randint(1, 15), rng.randint(1, 15), rng.uniform(0.1, 0.9)))
    cases.append(_grid(rng, MAXN, MAXN, 0.6))
    return [(g,) for g in cases]


def bench(rng):
    # Max size: many small islands, sizes near the percolation threshold, one big island.
    return [(_grid(rng, MAXN, MAXN, p),) for p in (0.3, 0.5, 0.6, 0.6, 0.7, 0.9)]


def reference(grid):
    """Union-find over the runs of land in each row."""
    parent = []

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    above = [None] * len(grid[0])
    for row in grid:
        ids, prev = [], None
        for c, cell in enumerate(row):
            if cell == "0":
                prev = None
            else:
                if prev is None:
                    prev = len(parent)
                    parent.append(prev)
                if above[c] is not None:
                    parent[find(above[c])] = find(prev)
            ids.append(prev)
        above = ids
    return sum(parent[x] == x for x in range(len(parent)))
