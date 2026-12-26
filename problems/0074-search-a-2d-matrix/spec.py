"""74. Search a 2D Matrix (Medium) - https://leetcode.com/problems/search-a-2d-matrix/

Constraints: 1 <= m, n <= 100, -1e4 <= matrix[i][j], target <= 1e4, rows sorted, every row starts
above the end of the previous one.
"""
TITLE = "74. Search a 2D Matrix"
SIGNATURE = "searchMatrix(matrix: int[][], target: int) -> bool"

MAXN = 100
LIM = 10**4


def _matrix(rng, m, n, lim=LIM):
    vals = sorted(rng.sample(range(-lim, lim + 1), m * n))
    return [vals[i * n:(i + 1) * n] for i in range(m)]


def tests(rng):
    example = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    cases = [
        # LeetCode examples
        (example, 3),
        (example, 13),
        # edge cases
        ([[1]], 1),
        ([[1]], 0),
        ([[1]], 2),
        ([[1, 3]], 3),
        ([[1], [3]], 3),
        ([[1], [3]], 2),
        ([[1, 1]], 1),
        ([[1, 1], [2, 2]], 2),
        ([[-LIM, LIM]], LIM),
    ]
    cases += [(example, t) for t in range(0, 62)]
    for m in range(1, 5):
        for n in range(1, 5):
            grid = [[2 * (i * n + j) for j in range(n)] for i in range(m)]
            cases += [(grid, t) for t in range(-1, 2 * m * n)]
    big = _matrix(rng, MAXN, MAXN)
    cases += [(big, big[0][0]), (big, big[-1][-1]), (big, big[50][0]), (big, big[49][-1]), (big, LIM), (big, -LIM)]
    cases += [(big, rng.randint(-LIM, LIM)) for _ in range(20)]
    return cases


def bench(rng):
    # About 14 steps per call, natively well below a microsecond: many cases, half of them hits.
    cases = []
    for k in range(400):
        grid = _matrix(rng, MAXN, MAXN)
        cases.append((grid, rng.choice(rng.choice(grid)) if k % 2 else rng.randint(-LIM, LIM)))
    return cases


def check(args, got):
    grid, target = args
    want = any(target in row for row in grid)
    return got is want or f"expected {want}"
