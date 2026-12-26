/**
 * @param {string} text1
 * @param {string} text2
 * @return {number}
 */
var longestCommonSubsequence = function (text1, text2) {
    const n = text2.length, codes = Uint8Array.from(text2, (c) => c.charCodeAt(0));
    const row = new Int32Array(n + 1); // row[j]: result for the current prefix of text1 and text2[:j]
    for (let i = 0; i < text1.length; i++) {
        const a = text1.charCodeAt(i);
        let diag = 0;
        for (let j = 1; j <= n; j++) {
            const up = row[j];
            row[j] = a === codes[j - 1] ? diag + 1 : Math.max(up, row[j - 1]);
            diag = up;
        }
    }
    return row[n];
};
