"""54. Spiral Matrix (Medium) - https://leetcode.com/problems/spiral-matrix/

Constraints: 1 <= m, n <= 10, -100 <= matrix[i][j] <= 100.
"""
TITLE = "54. Spiral Matrix"
SIGNATURE = "spiralOrder(matrix: int[][]) -> list<int>"

MAXN = 10


def _matrix(rng, m, n):
    return [[rng.randint(-100, 100) for _ in range(n)] for _ in range(m)]


def tests(rng):
    cases = [
        # LeetCode examples
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
        # edge cases
        [[1]],
        [[1, 2]],
        [[1], [2]],
    ]
    # every shape
    cases += [_matrix(rng, m, n) for m in range(1, MAXN + 1) for n in range(1, MAXN + 1)]
    return [(c,) for c in cases]


def bench(rng):
    # At most 100 cells per matrix, so use many cases.
    return [(_matrix(rng, MAXN, MAXN),) for _ in range(10000)]


def reference(matrix):
    """Take the first row, turn the rest counterclockwise, repeat."""
    out = []
    while matrix:
        out += matrix[0]
        matrix = list(zip(*matrix[1:]))[::-1]
    return out
