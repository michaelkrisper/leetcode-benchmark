"""64. Minimum Path Sum (Medium) - https://leetcode.com/problems/minimum-path-sum/

Constraints: 1 <= m, n <= 200, 0 <= grid[i][j] <= 200.
"""
TITLE = "64. Minimum Path Sum"
SIGNATURE = "minPathSum(grid: int[][]) -> int"

MAXN = 200


def _grid(rng, m, n, top=200):
    return [[rng.randint(0, top) for _ in range(n)] for _ in range(m)]


def tests(rng):
    cases = [
        # LeetCode examples
        [[1, 3, 1], [1, 5, 1], [4, 2, 1]],
        [[1, 2, 3], [4, 5, 6]],
        # edge cases
        [[0]],
        [[7]],
        [[1, 2, 3]],
        [[1], [2], [3]],
        [[0, 0], [0, 0]],
        [[1, 100], [2, 3]],
        [[1, 2], [100, 3]],
        [[200] * MAXN] * MAXN,
        _grid(rng, 1, MAXN),
        _grid(rng, MAXN, 1),
    ]
    cases += [_grid(rng, rng.randint(1, 15), rng.randint(1, 15), rng.choice([1, 9, 200])) for _ in range(200)]
    cases.append(_grid(rng, MAXN, MAXN))
    return [(c,) for c in cases]


def bench(rng):
    return [(_grid(rng, MAXN, MAXN),) for _ in range(30)]


def reference(grid):
    """Diagonal by diagonal from the target back to the start: cost of the best way to the end."""
    m, n = len(grid), len(grid[0])
    best = {(m - 1, n - 1): grid[-1][-1]}
    for d in range(m + n - 3, -1, -1):
        best = {(i, d - i): grid[i][d - i] + min(best.get((i + 1, d - i), 10**9), best.get((i, d - i + 1), 10**9))
                for i in range(max(0, d - n + 1), min(m, d + 1))}
    return best[0, 0]
