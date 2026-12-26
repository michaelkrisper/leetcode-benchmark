bool searchMatrix(int** matrix, int matrixSize, int* matrixColSize, int target) {
    int n = matrixColSize[0];
    int lo = 0, hi = matrixSize * n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        int x = matrix[mid / n][mid % n];
        if (x == target) return true;
        if (x < target) lo = mid + 1;
        else hi = mid;
    }
    return false;
}
