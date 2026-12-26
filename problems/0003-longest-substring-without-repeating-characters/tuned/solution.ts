// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
// @in s Uint8Array = toBytes($)
const mark = new Int32Array(256); // mark[c] === id: c occurs in the part of the window checked so far
let id = 0;

function lengthOfLongestSubstring(s: Uint8Array): number {
    let best = 0;
    for (let start = 0; start + best < s.length && best < 95; ) {
        let i = start + best;
        for (id++; i >= start && mark[s[i]] !== id; i--) mark[s[i]] = id;
        if (i < start) best++;
        else start = i + 1;
    }
    return best;
}

function toBytes(s: string): Uint8Array {
    return Uint8Array.from([...s], (c) => c.charCodeAt(0));
}
