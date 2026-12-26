// @algo Last position of each letter in a typed array that is kept between calls, one simple branch per character
const last = new Int32Array(128);

function partitionLabels(s: string): number[] {
    const n = s.length, res: number[] = [];
    for (let i = 0; i < n; i++) last[s.charCodeAt(i)] = i;
    let from = 0, end = 0;
    for (let i = 0; i < n; i++) {
        const l = last[s.charCodeAt(i)];
        if (l > end) end = l;
        if (i === end) {
            res.push(i + 1 - from);
            from = i + 1;
        }
    }
    return res;
}
