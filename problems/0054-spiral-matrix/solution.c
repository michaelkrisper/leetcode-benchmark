/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* spiralOrder(int** matrix, int matrixSize, int* matrixColSize, int* returnSize) {
    int top = 0, bottom = matrixSize, left = 0, right = matrixColSize[0];
    int* res = malloc(bottom * right * sizeof(int));
    int n = 0;
    while (top < bottom && left < right) {
        for (int c = left; c < right; c++) res[n++] = matrix[top][c];
        top++;
        right--;
        for (int r = top; r < bottom; r++) res[n++] = matrix[r][right];
        if (top < bottom) {
            bottom--;
            for (int c = right - 1; c >= left; c--) res[n++] = matrix[bottom][c];
        }
        if (left < right) {
            for (int r = bottom - 1; r >= top; r--) res[n++] = matrix[r][left];
            left++;
        }
    }
    *returnSize = n;
    return res;
}
