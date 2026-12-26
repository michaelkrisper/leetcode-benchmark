// @algo Digits as bytes: one addition adds 4 digits, adding 246 per byte makes the carry ripple by itself; one typed array instead of a node per digit
// @in l1 Digits = toDigits($)
// @in l2 Digits = toDigits($)
// @out = toNodes($)
type Digits = { words: Int32Array; size: number }; // 4 digits per word, one per byte, lowest first, then zeros

function toDigits(head: ListNode | null): Digits {
    const vals = __lc.fromList(head), words = new Int32Array(26);
    new Uint8Array(words.buffer).set(vals);
    return { words, size: vals.length };
}

function toNodes(d: Digits): ListNode | null {
    return __lc.toList(Array.from(new Uint8Array(d.words.buffer).subarray(0, d.size)));
}

function addTwoNumbers(l1: Digits, l2: Digits): Digits {
    const a = l1.words, b = l2.words, words = new Int32Array(26);
    let carry = 0;
    for (let i = 0; i < 26; i++) {
        const s = a[i] + b[i] + carry + 0xF6F6F6F6; // a byte overflows if its sum is at least 10
        carry = s > 0xFFFFFFFF ? 1 : 0;
        words[i] = s - (s >>> 7 & 0x01010101) * 246; // the others are 246 too large
    }
    const size = Math.max(l1.size, l2.size);
    return { words, size: size + (words[size >> 2] >> 8 * (size & 3) & 1) };
}
