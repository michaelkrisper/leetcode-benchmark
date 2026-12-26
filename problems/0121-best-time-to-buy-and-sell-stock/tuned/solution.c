// @algo Checks blocks of 64 days with SIMD for a better profit; almost all are skipped
enum { BLOCK = 64 };

int maxProfit(int* prices, int pricesSize) {
    int low = INT_MAX / 2, best = 0;
    for (int from = 0; from < pricesSize; from += BLOCK) {
        int n = pricesSize - from < BLOCK ? pricesSize - from : BLOCK, blockLow = INT_MAX, high = 0;
        const int* p = prices + from;
        for (int i = 0; i < n; i++) {
            blockLow = p[i] < blockLow ? p[i] : blockLow;
            high = p[i] > high ? p[i] : high;
        }
        if (high - (blockLow < low ? blockLow : low) > best) {
            for (int i = 0; i < n; i++) {
                low = p[i] < low ? p[i] : low;
                best = p[i] - low > best ? p[i] - low : best;
            }
        }
        low = blockLow < low ? blockLow : low;
    }
    return best;
}
