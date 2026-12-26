void setZeroes(int** matrix, int matrixSize, int* matrixColSize) {
    int m = matrixSize, n = matrixColSize[0];
    bool firstRow = false, firstCol = false;
    for (int j = 0; j < n; j++) firstRow |= matrix[0][j] == 0;
    for (int i = 0; i < m; i++) firstCol |= matrix[i][0] == 0;
    // the first row and column mark which columns and rows to clear
    for (int i = 1; i < m; i++) {
        for (int j = 1; j < n; j++) {
            if (matrix[i][j] == 0) matrix[i][0] = matrix[0][j] = 0;
        }
    }
    for (int i = 1; i < m; i++) {
        for (int j = 1; j < n; j++) {
            if (matrix[i][0] == 0 || matrix[0][j] == 0) matrix[i][j] = 0;
        }
    }
    if (firstRow) {
        for (int j = 0; j < n; j++) matrix[0][j] = 0;
    }
    if (firstCol) {
        for (int i = 0; i < m; i++) matrix[i][0] = 0;
    }
}
