// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
const START = 1 << 14;
const kinds = new Uint8Array(2 * START); // of the open brackets; starts in the middle, bad input can also go down

function isValid(s: string): boolean {
    let top = START, bad = 0;
    kinds[top - 1] = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i), kind = c >> 4, closing = c + 1 >> 1 & 1; // same kind for both brackets of a pair
        kinds[top] = kind;
        bad |= -closing & (kinds[top - 1] ^ kind);
        top += 1 - 2 * closing;
    }
    return bad === 0 && top === START;
}
