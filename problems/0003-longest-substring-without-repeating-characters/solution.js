/**
 * @param {string} s
 * @return {number}
 */
var lengthOfLongestSubstring = function (s) {
    const last = new Int32Array(128); // 1 + last index of each ASCII char = earliest valid window start
    let start = 0, best = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i);
        start = Math.max(start, last[c]);
        last[c] = i + 1;
        best = Math.max(best, i + 1 - start);
    }
    return best;
};
