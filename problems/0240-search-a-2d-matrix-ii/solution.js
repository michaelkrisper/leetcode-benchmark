/**
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
var searchMatrix = function (matrix, target) {
    // from the top right corner: left is smaller, down is larger
    let r = 0, c = matrix[0].length - 1;
    while (r < matrix.length && c >= 0) {
        const x = matrix[r][c];
        if (x === target) return true;
        if (x > target) c--;
        else r++;
    }
    return false;
};
