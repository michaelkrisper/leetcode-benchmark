// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length
const heads = new Int16Array(2048), next = new Int16Array(1000); // words with the same hash

/** Hash of the first and last four letters and the length of a[from..from + len). */
function slotOf(a: string, from: number, len: number): number {
    const end = from + len;
    if (len < 4) return (a.charCodeAt(from) + a.charCodeAt(from + (len >> 1)) * 29 + a.charCodeAt(end - 1) * 379) & 2047;
    const first = a.charCodeAt(from) | a.charCodeAt(from + 1) << 8 | a.charCodeAt(from + 2) << 16 | a.charCodeAt(from + 3) << 24;
    const last = a.charCodeAt(end - 4) | a.charCodeAt(end - 3) << 8 | a.charCodeAt(end - 2) << 16 | a.charCodeAt(end - 1) << 24;
    return Math.imul(Math.imul(first, 0x9E3779B1) ^ (last + len), 0x85EBCA77) >>> 21;
}

function wordBreak(s: string, wordDict: string[]): boolean {
    heads.fill(-1);
    let lens = 0, behind = 1; // bit k: a word has length k; s can be split up to k letters before the current end
    for (let w = 0; w < wordDict.length; w++) {
        const len = wordDict[w].length, slot = slotOf(wordDict[w], 0, len);
        next[w] = heads[slot];
        heads[slot] = w;
        lens |= 1 << len;
    }
    for (let end = 1; end <= s.length; end++) {
        behind <<= 1;
        for (let open = lens & behind; open !== 0; open &= open - 1) {
            const len = 31 - Math.clz32(open & -open), from = end - len;
            let w = heads[slotOf(s, from, len)];
            while (w >= 0 && !(wordDict[w].length === len && s.startsWith(wordDict[w], from))) w = next[w];
            if (w >= 0) {
                behind |= 1;
                break;
            }
        }
    }
    return (behind & 1) !== 0;
}
