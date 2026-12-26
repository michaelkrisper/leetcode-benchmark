static void swap(int* a, int* b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void rotate(int** matrix, int matrixSize, int* matrixColSize) {
    // transpose, then mirror every row
    for (int i = 0; i < matrixSize; i++) {
        for (int j = 0; j < i; j++) swap(&matrix[i][j], &matrix[j][i]);
    }
    for (int i = 0; i < matrixSize; i++) {
        for (int lo = 0, hi = matrixSize - 1; lo < hi; lo++, hi--) swap(&matrix[i][lo], &matrix[i][hi]);
    }
}
