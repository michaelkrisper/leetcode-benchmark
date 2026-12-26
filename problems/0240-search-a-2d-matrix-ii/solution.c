bool searchMatrix(int** matrix, int matrixSize, int* matrixColSize, int target) {
    // from the top right corner: left is smaller, down is larger
    int r = 0, c = matrixColSize[0] - 1;
    while (r < matrixSize && c >= 0) {
        int x = matrix[r][c];
        if (x == target) return true;
        if (x > target) c--;
        else r++;
    }
    return false;
}
