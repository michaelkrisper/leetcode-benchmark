/**
 * @param {number[]} height
 * @return {number}
 */
var trap = function (height) {
    let lo = 0, hi = height.length - 1;
    let maxLo = 0, maxHi = 0, water = 0;
    while (lo < hi) {
        if (height[lo] < height[hi]) {
            maxLo = Math.max(maxLo, height[lo]);
            water += maxLo - height[lo++];
        } else {
            maxHi = Math.max(maxHi, height[hi]);
            water += maxHi - height[hi--];
        }
    }
    return water;
};
