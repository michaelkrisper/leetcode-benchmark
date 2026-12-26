// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out = toLists($)
type Partitions = { s: string; rows: Int32Array }; // lengths of the pieces, one byte each: 4 numbers per partition

const suffixes = new Int32Array(4 << 15); // partitions of all suffixes except the whole string

function partition(s: string): Partitions {
    const n = s.length;
    const first = new Array(17).fill(0), count = new Array(17).fill(0), ends = new Array(17).fill(0); // ends[i] bit e: s[i..e) is a palindrome
    for (let center = 0; center < 2 * n; center++) {
        for (let l = center >> 1, r = (center + 1) >> 1; l >= 0 && r < n && s[l] === s[r]; l--, r++) ends[l] |= 2 << r;
    }
    let total = 4;
    count[n] = 4;
    for (let i = n - 1; i > 0; i--) {
        first[i] = total;
        total = extend(suffixes, total, i);
        count[i] = total - first[i];
    }
    for (let e = 1; e <= n; e++) if (ends[0] >> e & 1) count[0] += count[e];
    const rows = new Int32Array(count[0]);
    extend(rows, 0, 0);
    return { s, rows };

    function extend(to: Int32Array, at: number, i: number): number {
        for (let e = i + 1; e <= n; e++) {
            if ((ends[i] >> e & 1) === 0) continue;
            prepend(e - i, first[e], count[e], to, at);
            at += count[e];
        }
        return at;
    }
}

function prepend(piece: number, from: number, n: number, to: Int32Array, at: number): void {
    for (let end = from + n; from < end; from += 4, at += 4) {
        const a = suffixes[from], b = suffixes[from + 1], c = suffixes[from + 2], d = suffixes[from + 3];
        to[at] = a << 8 | piece;
        to[at + 1] = b << 8 | a >>> 24;
        to[at + 2] = c << 8 | b >>> 24;
        to[at + 3] = d << 8 | c >>> 24;
    }
}

function toLists(p: Partitions): string[][] {
    const lens = new Uint8Array(p.rows.buffer), out: string[][] = [];
    for (let i = 0; i < lens.length; i += 16) {
        const pieces: string[] = [];
        for (let at = 0, k = i; at < p.s.length; at += lens[k++]) pieces.push(p.s.slice(at, at + lens[k]));
        out.push(pieces);
    }
    return out;
}
