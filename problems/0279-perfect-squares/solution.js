/**
 * @param {number} n
 * @return {number}
 */
var numSquares = function (n) {
    const count = new Array(n + 1).fill(0);
    for (let i = 1; i <= n; i++) {
        let best = i;
        for (let j = 1; j * j <= i; j++) best = Math.min(best, count[i - j * j]);
        count[i] = best + 1;
    }
    return count[n];
};
