/**
 * @param {number[][]} matrix
 * @return {void} Do not return anything, modify matrix in-place instead.
 */
var rotate = function (matrix) {
    // transpose, then mirror every row
    for (let i = 0; i < matrix.length; i++) {
        for (let j = 0; j < i; j++) {
            const t = matrix[i][j];
            matrix[i][j] = matrix[j][i];
            matrix[j][i] = t;
        }
    }
    for (const row of matrix) row.reverse();
};
