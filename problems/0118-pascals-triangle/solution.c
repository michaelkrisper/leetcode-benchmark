/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** generate(int numRows, int* returnSize, int** returnColumnSizes) {
    int** res = malloc(numRows * sizeof(int*));
    *returnSize = numRows;
    *returnColumnSizes = malloc(numRows * sizeof(int));
    for (int i = 0; i < numRows; i++) {
        int* row = malloc((i + 1) * sizeof(int));
        row[0] = row[i] = 1;
        for (int j = 1; j < i; j++) row[j] = res[i - 1][j - 1] + res[i - 1][j];
        res[i] = row;
        (*returnColumnSizes)[i] = i + 1;
    }
    return res;
}
