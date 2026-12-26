// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
const reach = new Int32Array(10000 / 32 + 2), next = new Int32Array(10000 / 32 + 2);

function coinChange(coins: number[], amount: number): number {
    if (amount === 0) return 0;
    const words = (amount >> 5) + 1;
    reach.fill(0); // bit a: amount a is possible with at most n coins
    reach[0] = 1;
    for (let n = 1; ; n++) {
        next.set(reach);
        for (const coin of coins) {
            if (coin <= amount) addShifted(words, coin >> 5, coin & 31);
        }
        if ((next[amount >> 5] >>> amount & 1) !== 0) return n; // shifts use the low 5 bits only
        let same = true;
        for (let w = 0; w < words && same; w++) same = next[w] === reach[w];
        if (same) return -1;
        reach.set(next);
    }
}

function addShifted(words: number, skip: number, shift: number) {
    let prev = 0;
    for (let w = skip; w < words; w++) {
        const r = reach[w - skip];
        next[w] |= r << shift | prev >>> 1 >>> (31 - shift);
        prev = r;
    }
}
