/**
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
var searchMatrix = function (matrix, target) {
    const n = matrix[0].length;
    let lo = 0, hi = matrix.length * n;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        const x = matrix[Math.floor(mid / n)][mid % n];
        if (x === target) return true;
        if (x < target) lo = mid + 1;
        else hi = mid;
    }
    return false;
};
