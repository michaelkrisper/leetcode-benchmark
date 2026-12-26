// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
int coinChange(int* coins, int coinsSize, int amount) {
    if (amount == 0) return 0;
    enum { WORDS = 10000 / 64 + 1 };
    uint64_t reach[WORDS] = {1}, next[WORDS];  // bit a: amount a is possible with at most n coins
    int words = amount / 64 + 1;
    for (int n = 1;; n++) {
        memcpy(next, reach, sizeof next);
        for (int i = 0; i < coinsSize; i++) {
            if (coins[i] > amount) continue;
            int skip = coins[i] / 64, shift = coins[i] % 64;
            next[skip] |= reach[0] << shift;
            for (int w = skip + 1; w < words; w++)
                next[w] |= reach[w - skip] << shift | reach[w - skip - 1] >> 1 >> (63 - shift);
        }
        if (next[amount / 64] >> amount % 64 & 1) return n;
        if (memcmp(next, reach, words * sizeof *next) == 0) return -1;
        memcpy(reach, next, sizeof next);
    }
}
