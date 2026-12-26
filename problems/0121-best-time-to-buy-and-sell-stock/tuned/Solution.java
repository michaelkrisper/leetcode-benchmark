// @algo Checks blocks of 512 days with minimum and maximum (SIMD by the JIT) for a better profit; almost all are skipped
class Solution {
    private static final int BLOCK = 512;

    public int maxProfit(int[] prices) {
        int low = Integer.MAX_VALUE / 2, best = 0;
        for (int from = 0; from < prices.length; from += BLOCK) {
            int to = Math.min(prices.length, from + BLOCK), blockLow = low(prices, from, to);
            if (high(prices, from, to) - Math.min(low, blockLow) > best) {
                for (int i = from; i < to; i++) {
                    low = Math.min(low, prices[i]);
                    best = Math.max(best, prices[i] - low);
                }
            }
            low = Math.min(low, blockLow);
        }
        return best;
    }

    private static int low(int[] prices, int from, int to) {
        int low = Integer.MAX_VALUE;
        for (int i = from; i < to; i++) low = Math.min(low, prices[i]);
        return low;
    }

    private static int high(int[] prices, int from, int to) {
        int high = 0;
        for (int i = from; i < to; i++) high = Math.max(high, prices[i]);
        return high;
    }
}
