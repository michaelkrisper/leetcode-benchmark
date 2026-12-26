// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
class Solution {
public:
    int coinChange(span<const int> coins, int amount) {
        if (amount == 0) return 0;
        array<uint64_t, 10000 / 64 + 1> reach{1}, next;  // bit a: amount a is possible with at most n coins
        int words = amount / 64 + 1;
        for (int n = 1;; ++n) {
            next = reach;
            for (int coin : coins) {
                if (coin > amount) continue;
                int skip = coin / 64, shift = coin % 64;
                next[skip] |= reach[0] << shift;
                for (int w = skip + 1; w < words; ++w)
                    next[w] |= reach[w - skip] << shift | reach[w - skip - 1] >> 1 >> (63 - shift);
            }
            if (next[amount / 64] >> amount % 64 & 1) return n;
            if (equal(next.begin(), next.begin() + words, reach.begin())) return -1;
            reach = next;
        }
    }
};
