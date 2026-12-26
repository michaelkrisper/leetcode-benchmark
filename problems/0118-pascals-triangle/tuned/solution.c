// @algo All rows in one single array instead of 30 separate ones
// @out Triangle = toRows($)
typedef struct {
    int* cells;  // row i starts at i * (i + 1) / 2
    int rows;
} Triangle;

Triangle generate(int numRows) {
    int* above = malloc(numRows * (numRows + 1) / 2 * sizeof(int));
    Triangle res = {above, numRows};
    for (int i = 0; i < numRows; i++) {
        int* restrict row = above + i;
        row[0] = row[i] = 1;
        for (int j = 1; j < i; j++) row[j] = above[j - 1] + above[j];
        above = row;
    }
    return res;
}

static int** toRows(Triangle t, int* size, int** cols) {
    int** rows = malloc(t.rows * sizeof(int*));
    *cols = malloc(t.rows * sizeof(int));
    for (int i = 0, *row = t.cells; i < t.rows; row += ++i) {
        rows[i] = memcpy(malloc((i + 1) * sizeof(int)), row, (i + 1) * sizeof(int));
        (*cols)[i] = i + 1;
    }
    *size = t.rows;
    return rows;
}
