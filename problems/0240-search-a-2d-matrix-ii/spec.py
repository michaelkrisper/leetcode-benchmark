"""240. Search a 2D Matrix II (Medium) - https://leetcode.com/problems/search-a-2d-matrix-ii/

Constraints: 1 <= m, n <= 300, -1e9 <= matrix[i][j], target <= 1e9, rows and columns sorted ascending.
"""
TITLE = "240. Search a 2D Matrix II"
SIGNATURE = "searchMatrix(matrix: int[][], target: int) -> bool"

MAXN = 300
LIM = 10**9


def _matrix(rng, m, n, lo, hi, step=1):
    """Sorting the rows and then the columns leaves both sorted."""
    rows = [sorted(rng.randrange(lo, hi + 1, step) for _ in range(n)) for _ in range(m)]
    cols = [sorted(c) for c in zip(*rows)]
    return [list(r) for r in zip(*cols)]


def tests(rng):
    example = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
    cases = [
        # LeetCode examples
        (example, 5),
        (example, 20),
        # edge cases
        ([[1]], 1),
        ([[1]], 0),
        ([[1]], 2),
        ([[1, 3, 5]], 3),
        ([[1, 3, 5]], 4),
        ([[1], [3], [5]], 5),
        ([[1], [3], [5]], 2),
        ([[-LIM, LIM]], LIM),
        ([[-LIM, LIM]], -LIM),
        ([[-5]], -5),
    ]
    cases += [(example, t) for t in range(0, 32)]
    for _ in range(200):
        span = rng.choice([5, 100, LIM])
        a = _matrix(rng, rng.randint(1, 15), rng.randint(1, 15), -span, span)
        cases.append((a, rng.choice(rng.choice(a)) if rng.random() < 0.5 else rng.randint(-span, span)))
    a = _matrix(rng, MAXN, MAXN, -LIM, LIM)
    cases += [(a, a[0][0]), (a, a[-1][-1]), (a, a[-1][0]), (a, a[0][-1]), (a, LIM), (a, -LIM)]
    return cases


def bench(rng):
    # At most m + n steps per call, natively below a microsecond. Only even values up to 998 keep
    # the input file small; odd targets are never found, so the walk goes on to the border.
    return [(_matrix(rng, MAXN, MAXN, 0, 998, 2), rng.randrange(301, 700, 2)) for _ in range(60)]


def check(args, got):
    matrix, target = args
    want = any(target in row for row in matrix)
    return got is want or f"expected {want}"
