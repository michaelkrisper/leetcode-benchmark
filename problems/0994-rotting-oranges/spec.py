"""994. Rotting Oranges (Medium) - https://leetcode.com/problems/rotting-oranges/

Constraints: 1 <= m, n <= 10, grid[i][j] is 0 (empty), 1 (fresh) or 2 (rotten).
"""
TITLE = "994. Rotting Oranges"
SIGNATURE = "orangesRotting(grid: int[][]) -> int"

MAXN = 10


def _grid(rng, m, n, p_empty, p_rotten):
    return [[0 if rng.random() < p_empty else 2 if rng.random() < p_rotten else 1 for _ in range(n)] for _ in range(m)]


def _spiral():
    """One rotten orange at the start of a long corridor."""
    rows = [
        "2111111111",
        "0000000001",
        "1111111111",
        "1000000000",
        "1111111111",
        "0000000001",
        "1111111111",
        "1000000000",
        "1111111111",
        "0000000001",
    ]
    return [[int(c) for c in row] for row in rows]


def tests(rng):
    cases = [
        # LeetCode examples
        [[2, 1, 1], [1, 1, 0], [0, 1, 1]],
        [[2, 1, 1], [0, 1, 1], [1, 0, 1]],
        [[0, 2]],
        # edge cases
        [[0]],
        [[1]],
        [[2]],
        [[1, 2]],
        [[1], [2]],
        [[1, 0, 2]],
        [[2, 2], [1, 1], [0, 0], [2, 0]],
        [[0, 0], [0, 0]],
        [[2] + [1] * (MAXN - 1)] + [[1] * MAXN for _ in range(MAXN - 1)],
        [[1] * MAXN for _ in range(MAXN)],
        [[2] * MAXN for _ in range(MAXN)],
        _spiral(),
    ]
    for _ in range(400):
        m, n = rng.randint(1, MAXN), rng.randint(1, MAXN)
        cases.append(_grid(rng, m, n, rng.choice([0, 0.1, 0.3, 0.5]), rng.choice([0.02, 0.1, 0.4])))
    return [(c,) for c in cases]


def bench(rng):
    # At most 100 cells, so use many cases; few rotten oranges make the search long.
    cases = []
    for k in range(5000):
        grid = _grid(rng, MAXN, MAXN, (0, 0.1, 0.2)[k % 3], 0)
        for _ in range(1 + k % 2):
            grid[rng.randrange(MAXN)][rng.randrange(MAXN)] = 2
        cases.append((grid,))
    return cases


def reference(grid):
    """Minute by minute on bit masks; an extra empty column separates the rows."""
    width = len(grid[0]) + 1
    fresh = rotten = 0
    for i, row in enumerate(grid):
        for j, x in enumerate(row):
            fresh |= (x == 1) << (i * width + j)
            rotten |= (x == 2) << (i * width + j)
    minutes = 0
    while fresh:
        new = (rotten << 1 | rotten >> 1 | rotten << width | rotten >> width) & fresh
        if not new:
            return -1
        fresh ^= new
        rotten = new
        minutes += 1
    return minutes
