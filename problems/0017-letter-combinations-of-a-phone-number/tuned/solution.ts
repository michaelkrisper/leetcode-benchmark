// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out = toStrings($)
type Words = { words: Int32Array; len: number }; // four characters each, the first len count

const KEYS = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"];

function letterCombinations(digits: string): Words {
    const n = digits.length;
    let total = Math.min(1, n), size = 1;
    for (let i = 0; i < n; i++) total *= KEYS[digits.charCodeAt(i) - 50].length;
    const words = new Int32Array(total);
    for (let i = 0; i < n; i++) {
        const letters = KEYS[digits.charCodeAt(i) - 50];
        for (let k = letters.length - 1; k >= 0; k--) {
            const letter = letters.charCodeAt(k) << 8 * i, to = k * size;
            for (let j = 0; j < size; j++) words[to + j] = words[j] | letter;
        }
        size *= letters.length;
    }
    return { words, len: n };
}

function toStrings(w: Words): string[] {
    return Array.from(w.words, (x) => String.fromCharCode(x & 255, x >> 8 & 255, x >> 16 & 255, x >> 24).slice(0, w.len));
}
