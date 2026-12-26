/**
 * @param {string} s
 * @param {string} p
 * @return {number[]}
 */
var findAnagrams = function (s, p) {
    const need = new Array(26).fill(0); // letters of p minus letters in the window
    for (let i = 0; i < p.length; i++) need[p.charCodeAt(i) - 97]++;
    const m = p.length;
    let missing = m;
    const res = [];
    for (let i = 0; i < s.length; i++) {
        if (need[s.charCodeAt(i) - 97]-- > 0) missing--;
        if (i >= m && ++need[s.charCodeAt(i - m) - 97] > 0) missing++;
        if (missing === 0) res.push(i - m + 1);
    }
    return res;
};
