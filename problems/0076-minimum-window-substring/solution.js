/**
 * @param {string} s
 * @param {string} t
 * @return {string}
 */
var minWindow = function (s, t) {
    const need = new Array(128).fill(0);
    for (let i = 0; i < t.length; i++) need[t.charCodeAt(i)]++;
    let missing = t.length;
    let start = 0, best = Infinity;
    let left = 0;
    for (let right = 0; right < s.length; right++) {
        if (need[s.charCodeAt(right)]-- > 0) missing--;
        while (missing === 0) {
            if (right + 1 - left < best) {
                start = left;
                best = right + 1 - left;
            }
            if (++need[s.charCodeAt(left++)] > 0) missing++;
        }
    }
    return best === Infinity ? "" : s.substring(start, start + best);
};
