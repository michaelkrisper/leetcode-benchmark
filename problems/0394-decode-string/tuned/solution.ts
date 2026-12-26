// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once; Buffer instead of string. The normal solution looks faster because V8 only links the text there and builds it after the measurement
// @out = $.latin1Slice()
type Bytes = Uint8Array & { latin1Slice(): string };
declare const Buffer: { allocUnsafeSlow(size: number): Bytes }; // Node.js

const starts = new Int32Array(16), times = new Int32Array(16);

function decodedLength(s: string): number {
    let depth = 0, count = 0, len = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i);
        if (c >= 97) {
            len++;
        } else if (c <= 57) {
            count = 10 * count + (c - 48);
        } else if (c === 91) { // [
            starts[depth] = len;
            times[depth++] = count;
            count = 0;
        } else {
            const start = starts[--depth];
            len = start + (len - start) * times[depth];
        }
    }
    return len;
}

function decodeString(s: string): Bytes {
    const out = Buffer.allocUnsafeSlow(decodedLength(s)); // not zeroed
    let depth = 0, count = 0, end = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i);
        if (c >= 97) {
            out[end++] = c;
        } else if (c <= 57) {
            count = 10 * count + (c - 48);
        } else if (c === 91) { // [
            starts[depth] = end;
            times[depth++] = count;
            count = 0;
        } else {
            const start = starts[--depth], size = end - start, all = start + size * times[depth];
            // whole groups up to 64 bytes one by one: calls into C++ only pay off for longer copies
            const small = Math.min(all, start + size * Math.ceil(64 / size));
            for (let from = start; end < small; ) out[end++] = out[from++];
            while (end < all) {
                const n = Math.min(end - start, all - end);
                out.copyWithin(end, start, start + n);
                end += n;
            }
        }
    }
    return out;
}
