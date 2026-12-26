/**
 * @param {string} text1
 * @param {string} text2
 * @return {number}
 */
var longestCommonSubsequence = function (text1, text2) {
    const n = text2.length;
    const row = new Array(n + 1).fill(0); // row[j]: result for the current prefix of text1 and text2[:j]
    for (const a of text1) {
        let diag = 0;
        for (let j = 1; j <= n; j++) {
            const up = row[j];
            row[j] = a === text2[j - 1] ? diag + 1 : Math.max(up, row[j - 1]);
            diag = up;
        }
    }
    return row[n];
};
