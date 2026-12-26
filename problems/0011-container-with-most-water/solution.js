/**
 * @param {number[]} height
 * @return {number}
 */
var maxArea = function (height) {
    let lo = 0, hi = height.length - 1;
    let best = 0;
    while (lo < hi) {
        const width = hi - lo;
        const h = height[lo] < height[hi] ? height[lo++] : height[hi--];
        best = Math.max(best, h * width);
    }
    return best;
};
