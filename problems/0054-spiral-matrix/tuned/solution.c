// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix Matrix = toMatrix($)
typedef struct {
    int* cells;
    int rows, cols;
} Matrix;

static Matrix toMatrix(int** rows, int n, int* cols) {
    Matrix m = {malloc(n * cols[0] * sizeof(int)), n, cols[0]};
    for (int i = 0; i < n; i++) memcpy(m.cells + i * m.cols, rows[i], m.cols * sizeof(int));
    return m;
}

int* spiralOrder(Matrix m, int* returnSize) {
    int* res = malloc(m.rows * m.cols * sizeof(int));
    int* out = res;
    const int* cell = m.cells - 1;
    int length[2] = {m.cols, m.rows - 1}, step[4] = {1, m.cols, -1, -m.cols};
    for (int turn = 0; length[turn & 1] > 0; turn++) {
        for (int k = length[turn & 1]--, d = step[turn & 3]; k > 0; k--) *out++ = *(cell += d);
    }
    *returnSize = out - res;
    return res;
}
