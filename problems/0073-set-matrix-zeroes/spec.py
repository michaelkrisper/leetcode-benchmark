"""73. Set Matrix Zeroes (Medium) - https://leetcode.com/problems/set-matrix-zeroes/

Constraints: 1 <= m, n <= 200, -2^31 <= matrix[i][j] <= 2^31 - 1, in place.
"""
TITLE = "73. Set Matrix Zeroes"
SIGNATURE = "setZeroes(mut matrix: int[][]) -> void"

MAXN = 200
LO, HI = -(2**31), 2**31 - 1


def _matrix(rng, m, n, p_zero, span=HI):
    return [[0 if rng.random() < p_zero else rng.choice((-1, 1)) * rng.randint(1, span) for _ in range(n)]
            for _ in range(m)]


def tests(rng):
    cases = [
        # LeetCode examples
        [[1, 1, 1], [1, 0, 1], [1, 1, 1]],
        [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]],
        # edge cases
        [[0]],
        [[1]],
        [[1, 0]],
        [[1], [0]],
        [[1, 0, 3]],
        [[0, 1], [1, 1]],
        [[1, 0], [1, 1]],
        [[1, 1], [0, 1]],
        [[1, 1], [1, 0]],
        [[1, 1], [1, 1]],
        [[1, 2, 3, 4], [5, 0, 7, 8], [0, 10, 11, 12], [13, 14, 15, 0]],
        [[LO, HI], [0, LO]],
        [[0] * MAXN] * MAXN,
        _matrix(rng, 1, MAXN, 0.01),
        _matrix(rng, MAXN, 1, 0.01),
    ]
    for _ in range(300):
        cases.append(_matrix(rng, rng.randint(1, 8), rng.randint(1, 8), rng.choice([0.02, 0.1, 0.3]), 9))
    cases.append(_matrix(rng, MAXN, MAXN, 0.001))
    return [(c,) for c in cases]


def bench(rng):
    # About 20 zeros per matrix, i.e. some 10 % of the rows and columns get cleared.
    return [(_matrix(rng, MAXN, MAXN, 0.0005),) for _ in range(25)]


def reference(matrix):
    rows = {i for i, row in enumerate(matrix) if 0 in row}
    cols = {j for j, col in enumerate(zip(*matrix)) if 0 in col}
    return [[0 if i in rows or j in cols else x for j, x in enumerate(row)] for i, row in enumerate(matrix)]
