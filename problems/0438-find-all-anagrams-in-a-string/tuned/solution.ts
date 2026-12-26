// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
// @out = Array.from($)
const need = new Int32Array(128); // letters of p minus letters in the window

function findAnagrams(s: string, p: string): Int32Array {
    const m = p.length;
    if (m > s.length) return new Int32Array(0);
    need.fill(0);
    for (let i = 0; i < m; i++) need[p.charCodeAt(i)]++;
    let missing = m, size = 0;
    for (let i = 0; i < m; i++) if (need[s.charCodeAt(i)]-- > 0) missing--;
    const res = new Int32Array(s.length - m + 2);
    if (missing === 0) size++;
    for (let i = m; i < s.length; i++) {
        const c = s.charCodeAt(i), old = s.charCodeAt(i - m);
        missing -= 1 + (--need[c] >> 31); // counter not negative now: the letter was missing
        missing += 1 + (need[old]++ >> 31);
        res[size] = i - m + 1;
        if (missing === 0) size++;
    }
    return res.subarray(0, size);
}
