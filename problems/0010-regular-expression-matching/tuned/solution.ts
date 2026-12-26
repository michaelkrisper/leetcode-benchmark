// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
const letters = new Int32Array(128);

function isMatch(s: string, p: string): boolean {
    let any = 0, star = 0, bit = 1; // bit j: part j of the pattern (a letter with its star)
    for (let i = 0; i < p.length; i++) {
        const c = p.charCodeAt(i);
        if (c === 42) { // *
            star |= bit >> 1;
            continue;
        }
        if (c === 46) any |= bit; // .
        else letters[c] |= bit;
        bit <<= 1;
    }
    // Starred parts can be skipped: adding star carries a set bit through all following starred parts.
    let state = 1 | (((1 & star) + star) ^ star);
    for (let i = 0; i < s.length; i++) {
        const hit = state & (letters[s.charCodeAt(i)] | any);
        state = (hit & star) | (hit & ~star) << 1;
        state |= ((state & star) + star) ^ star;
    }
    for (let i = 0; i < p.length; i++) letters[p.charCodeAt(i)] = 0;
    return (state & bit) !== 0;
}
