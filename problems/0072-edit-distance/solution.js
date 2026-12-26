/**
 * @param {string} word1
 * @param {string} word2
 * @return {number}
 */
var minDistance = function (word1, word2) {
    const n = word2.length;
    const row = Array.from({ length: n + 1 }, (_, j) => j); // distances from the current prefix of word1 to all prefixes of word2
    for (const a of word1) {
        let diag = row[0]++;
        for (let j = 1; j <= n; j++) {
            const above = row[j];
            row[j] = a === word2[j - 1] ? diag : Math.min(diag, above, row[j - 1]) + 1;
            diag = above;
        }
    }
    return row[n];
};
