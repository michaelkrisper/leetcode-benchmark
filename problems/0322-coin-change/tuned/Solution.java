// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
class Solution {
    public int coinChange(int[] coins, int amount) {
        if (amount == 0) return 0;
        long[] reach = new long[amount / 64 + 1], next = new long[amount / 64 + 1];
        reach[0] = 1; // bit a: amount a is possible with at most n coins
        for (int n = 1; ; n++) {
            System.arraycopy(reach, 0, next, 0, reach.length);
            for (int coin : coins) {
                if (coin <= amount) addShifted(next, reach, coin);
            }
            if ((next[amount / 64] >>> amount & 1) != 0) return n; // shifts use the low 6 bits only
            if (Arrays.equals(next, reach)) return -1;
            System.arraycopy(next, 0, reach, 0, reach.length);
        }
    }

    private static void addShifted(long[] next, long[] reach, int coin) {
        int skip = coin / 64, left = coin, right = 63 - coin % 64;
        next[skip] |= reach[0] << left;
        for (int w = skip + 1; w < next.length; w++) {
            next[w] |= reach[w - skip] << left | reach[w - skip - 1] >>> 1 >>> right;
        }
    }
}
