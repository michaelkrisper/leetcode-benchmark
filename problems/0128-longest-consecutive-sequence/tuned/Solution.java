// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
class Solution {
    private static int[] from = new int[100000], to = new int[100000]; // kept between calls

    public int longestConsecutive(int[] nums) {
        if (nums.length == 0) return 0;
        for (int i = 0; i < nums.length; i++) from[i] = nums[i] ^ 0x80000000; // negative numbers first
        for (int shift = 0; shift < 32; shift += 11) {
            sortBy(from, to, nums.length, shift);
            int[] t = from;
            from = to;
            to = t;
        }
        return longestRun(from, nums.length);
    }

    private static void sortBy(int[] from, int[] to, int n, int shift) {
        int[] at = new int[2049];
        for (int i = 0; i < n; i++) at[(from[i] >>> shift & 2047) + 1]++;
        for (int v = 1; v < 2048; v++) at[v] += at[v - 1];
        for (int i = 0; i < n; i++) to[at[from[i] >>> shift & 2047]++] = from[i];
    }

    private static int longestRun(int[] sorted, int n) {
        int run = 1, best = 1;
        for (int i = 1; i < n; i++) {
            int diff = sorted[i] - sorted[i - 1];
            run = diff == 1 ? run + 1 : diff == 0 ? run : 1;
            best = Math.max(best, run);
        }
        return best;
    }
}
