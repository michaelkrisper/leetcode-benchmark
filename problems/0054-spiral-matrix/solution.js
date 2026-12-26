/**
 * @param {number[][]} matrix
 * @return {number[]}
 */
var spiralOrder = function (matrix) {
    const res = [];
    let top = 0, bottom = matrix.length, left = 0, right = matrix[0].length;
    while (top < bottom && left < right) {
        for (let c = left; c < right; c++) res.push(matrix[top][c]);
        top++;
        right--;
        for (let r = top; r < bottom; r++) res.push(matrix[r][right]);
        if (top < bottom) {
            bottom--;
            for (let c = right - 1; c >= left; c--) res.push(matrix[bottom][c]);
        }
        if (left < right) {
            for (let r = bottom - 1; r >= top; r--) res.push(matrix[r][left]);
            left++;
        }
    }
    return res;
};
