// @algo All reachable sums as a bit set: "+ x" is a shift by x bits, one machine word handles 64 sums at once
class Solution {
    public boolean canPartition(int[] nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;
        int half = total / 2, words = half / 64 + 1;
        long[] sums = new long[words + 2], next = new long[words + 2]; // bit s + 128: s is a sum of a subset
        sums[2] = 1;
        for (int x : nums) {
            add(sums, next, x / 64, x % 64);
            long[] t = sums;
            sums = next;
            next = t;
        }
        return (sums[2 + half / 64] >> half % 64 & 1) == 1;
    }

    private static void add(long[] sums, long[] next, int skip, int shift) {
        int rest = 63 - shift;
        for (int w = 2; w < sums.length; w++) next[w] = sums[w] | sums[w - skip] << shift | sums[w - skip - 1] >>> 1 >>> rest;
    }
}
