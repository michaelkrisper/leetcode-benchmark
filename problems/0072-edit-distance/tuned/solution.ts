// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 32 Zellen einer Spalte auf einmal
const WORDS = 16; // 500 letters
const match = new Int32Array(26 * WORDS), up = new Int32Array(WORDS), down = new Int32Array(WORDS);

function minDistance(word1: string, word2: string): number {
    const m = word1.length, words = (m + 31) >> 5, top = (m - 1) & 31;
    if (m === 0) return word2.length;
    match.fill(0); // positions of each letter in word1
    up.fill(-1); // cells one more or one less than the cell above
    down.fill(0);
    for (let i = 0; i < m; i++) match[(word1.charCodeAt(i) - 97) * WORDS + (i >> 5)] |= 1 << i; // shifts use the low 5 bits
    let dist = m;
    for (let j = 0; j < word2.length; j++) {
        const at = (word2.charCodeAt(j) - 97) * WORDS;
        let right = 0, left = 0, more = 1, less = 0; // cells one more or less than their left neighbor
        for (let w = 0; w < words; w++) {
            const u = up[w], d = down[w], eq = match[at + w], diag = eq | d, e = eq | less;
            const same = (((e & u) + u) ^ u) | e;
            right = d | ~(same | u);
            left = u & same;
            const r = right << 1 | more, l = left << 1 | less;
            more = right >>> 31;
            less = left >>> 31;
            up[w] = l | ~(diag | r);
            down[w] = r & diag;
        }
        dist += (right >>> top & 1) - (left >>> top & 1);
    }
    return dist;
}
