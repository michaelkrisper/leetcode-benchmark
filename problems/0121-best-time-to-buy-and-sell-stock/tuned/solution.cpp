// @algo Checks blocks of 64 days with SIMD for a better profit; almost all are skipped
class Solution {
public:
    int maxProfit(span<const int> prices) {
        int low = INT_MAX / 2, best = 0;
        for (size_t from = 0; from < prices.size(); from += 64) {
            auto block = prices.subspan(from, min<size_t>(64, prices.size() - from));
            int blockLow = INT_MAX, high = 0;
            for (int p : block) blockLow = min(blockLow, p), high = max(high, p);
            if (high - min(low, blockLow) > best) {
                for (int p : block) low = min(low, p), best = max(best, p - low);
            }
            low = min(low, blockLow);
        }
        return best;
    }
};
