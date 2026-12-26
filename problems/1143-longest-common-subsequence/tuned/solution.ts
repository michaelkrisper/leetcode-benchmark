// @algo Bit-parallel: one machine word computes 32 cells of a row at once with one addition including the carry
const WORDS = 32; // 1000 letters
const match = new Int32Array(26 * WORDS), row = new Int32Array(WORDS);

function longestCommonSubsequence(text1: string, text2: string): number {
    const words = (text1.length + 31) >> 5;
    match.fill(0); // positions of each letter in text1
    row.fill(-1); // bit i is 0 if the result grows with letter i of text1
    for (let i = 0; i < text1.length; i++) match[(text1.charCodeAt(i) - 97) * WORDS + (i >> 5)] |= 1 << i; // low 5 bits
    for (let j = 0; j < text2.length; j++) {
        const at = (text2.charCodeAt(j) - 97) * WORDS;
        let carry = 0;
        for (let w = 0; w < words; w++) {
            const v = row[w], eq = match[at + w], add = v & eq, sum = (v + add + carry) | 0;
            carry = (v & add | (v | add) & ~sum) >>> 31;
            row[w] = sum | (v & ~eq);
        }
    }
    let res = 0;
    for (let w = 0; w < words; w++) for (let v = ~row[w]; v !== 0; v &= v - 1) res++;
    return res;
}
