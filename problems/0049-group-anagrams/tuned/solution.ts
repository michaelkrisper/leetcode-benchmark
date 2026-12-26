// @algo Counts the letters of a word in 28 bytes and compares them as 7 integers in a flat hash table; the groups are stored one after the other in one array
// @out = toLists($)
type Groups = { strs: string[]; ends: Int32Array }; // all groups one after the other, end of each group

const MAXN = 10000, SLOTS = 1 << 15;
const letters = new Uint8Array(28), words = new Int32Array(letters.buffer); // number of a, b, c, ...
const counts = new Int32Array(7 * MAXN);
const table = new Uint16Array(SLOTS), group = new Uint16Array(MAXN); // table: number of the group + 1

function groupAnagrams(strs: string[]): Groups {
    const n = strs.length, starts = new Int32Array(n + 1);
    let size = 0;
    table.fill(0);
    for (let i = 0; i < n; i++) {
        const g = find(strs[i], size);
        if (g === size) size++;
        group[i] = g;
        starts[g + 1]++;
    }
    for (let g = 0; g < size; g++) starts[g + 1] += starts[g];
    const ends = starts.slice(1, size + 1), res: string[] = new Array(n).fill("");
    for (let i = 0; i < n; i++) res[starts[group[i]]++] = strs[i];
    return { strs: res, ends };
}

/** Number of the group with the same letters, size for a new one. */
function find(s: string, size: number): number {
    for (let k = 0; k < 7; k++) words[k] = 0;
    for (let i = 0; i < s.length; i++) letters[s.charCodeAt(i) - 97]++;
    let hash = 0;
    for (let k = 0; k < 7; k++) hash = Math.imul(hash ^ words[k], 0x9E3779B1) ^ hash >>> 15;
    let slot = hash >>> 17;
    for (; table[slot] !== 0; slot = (slot + 1) % SLOTS) {
        const g = table[slot] - 1;
        let k = 0;
        while (k < 7 && counts[7 * g + k] === words[k]) k++;
        if (k === 7) return g;
    }
    for (let k = 0; k < 7; k++) counts[7 * size + k] = words[k];
    table[slot] = size + 1;
    return size;
}

function toLists(g: Groups): string[][] {
    return Array.from(g.ends, (end, i) => g.strs.slice(i ? g.ends[i - 1] : 0, end));
}
