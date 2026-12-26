// @algo Ticks off existing numbers in a bit set (12 KB, fits into the L1 cache) instead of moving them around; the first free bit is the answer
class Solution {
    public int firstMissingPositive(int[] nums) {
        int n = nums.length;
        long[] seen = new long[n / 64 + 2];
        for (int num : nums) {
            int x = num - 1;
            if (x < 0 || x > n) x = n + 1; // too large, zero and negative: the bit after the possible answers
            seen[x >> 6] |= 1L << x;
        }
        int w = 0;
        while (seen[w] == -1) w++;
        return w * 64 + Long.numberOfTrailingZeros(~seen[w]) + 1;
    }
}
