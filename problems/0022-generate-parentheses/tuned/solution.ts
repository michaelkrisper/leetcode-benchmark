// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out = toStrings($)
type Words = { text: Int32Array; len: number }; // 16 characters per word (4 numbers), the first len count

const words: Int32Array[][] = [0, 1].map(() => Array.from({ length: 10 }, () => new Int32Array(1430))); // [length % 2][open brackets], bit i: bracket i opens
const FOUR = Int32Array.from({ length: 16 }, (_, b) => 0x29292929 - (b & 1) - ((b & 2) << 7) - ((b & 4) << 14) - ((b & 8) << 21)); // brackets for 4 bits, ')' is '(' + 1

function generateParenthesis(n: number): Words {
    const size = [new Array(10).fill(0), new Array(10).fill(0)];
    size[0][0] = 1;
    words[0][0][0] = 0;
    for (let p = 0; p < 2 * n; p++) {
        const from = words[p % 2], to = words[1 - p % 2], had = size[p % 2], has = size[1 - p % 2];
        for (let b = 0; b <= n; b++) {
            has[b] = 0;
            if (b >= 2 * n - p) continue;
            if (b > 0) has[b] = append(from[b - 1], had[b - 1], to[b], 0, 1 << p);
            has[b] = append(from[b + 1], had[b + 1], to[b], has[b], 0);
        }
    }
    const all = words[0][0], text = new Int32Array(4 * size[0][0]);
    for (let i = 0; i < size[0][0]; i++) {
        const w = all[i];
        text[4 * i] = FOUR[w & 15];
        text[4 * i + 1] = FOUR[w >> 4 & 15];
        text[4 * i + 2] = FOUR[w >> 8 & 15];
        text[4 * i + 3] = FOUR[w >> 12];
    }
    return { text, len: 2 * n };
}

function append(from: Int32Array, n: number, to: Int32Array, at: number, bracket: number): number {
    for (let i = 0; i < n; i++) to[at + i] = from[i] | bracket;
    return at + n;
}

function toStrings(w: Words): string[] {
    const bytes = new Uint8Array(w.text.buffer);
    return Array.from({ length: bytes.length / 16 }, (_, i) => String.fromCharCode(...bytes.subarray(16 * i, 16 * i + w.len)));
}
