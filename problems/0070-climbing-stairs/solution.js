/**
 * @param {number} n
 * @return {number}
 */
var climbStairs = function (n) {
    let prev = 0, cur = 1;
    while (n-- > 0) {
        const next = prev + cur;
        prev = cur;
        cur = next;
    }
    return cur;
};
