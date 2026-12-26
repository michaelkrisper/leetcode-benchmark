/**
 * @param {string} s
 * @param {string[]} wordDict
 * @return {boolean}
 */
var wordBreak = function (s, wordDict) {
    const words = new Set(wordDict);
    let longest = 0;
    for (const w of wordDict) longest = Math.max(longest, w.length);
    const ok = new Array(s.length + 1).fill(false); // ok[i]: the first i letters can be split
    ok[0] = true;
    for (let i = 1; i <= s.length; i++) {
        for (let k = 1; k <= Math.min(i, longest); k++) {
            if (ok[i - k] && words.has(s.slice(i - k, i))) {
                ok[i] = true;
                break;
            }
        }
    }
    return ok[s.length];
};
