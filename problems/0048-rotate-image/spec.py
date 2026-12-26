"""48. Rotate Image (Medium) - https://leetcode.com/problems/rotate-image/

Constraints: 1 <= n <= 20, -1000 <= matrix[i][j] <= 1000, rotate in place.
"""
TITLE = "48. Rotate Image"
SIGNATURE = "rotate(mut matrix: int[][]) -> void"

MAXN = 20


def _matrix(rng, n):
    return [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(n)]


def tests(rng):
    cases = [
        # LeetCode examples
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
        # edge cases
        [[1]],
        [[1, 2], [3, 4]],
        [[0, 0], [0, 0]],
    ]
    cases += [_matrix(rng, n) for n in range(1, MAXN + 1) for _ in range(5)]
    return [(c,) for c in cases]


def bench(rng):
    # At most 400 cells per matrix, so use many cases.
    return [(_matrix(rng, MAXN),) for _ in range(5000)]


def reference(matrix):
    return [list(row) for row in zip(*matrix[::-1])]
