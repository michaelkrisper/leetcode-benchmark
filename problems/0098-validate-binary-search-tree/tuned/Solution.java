// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root int[][] = Lc.flat($)
class Solution {
    private static final long[] LOW = new long[10001], HIGH = new long[10001]; // allowed values, exclusive; 0 = no node

    public boolean isValidBST(int[][] tree) {
        int[] vals = tree[0], left = tree[1], right = tree[2];
        long[] low = LOW, high = HIGH;
        long bad = 0;
        low[1] = -1L << 40;
        high[1] = 1L << 40;
        for (int i = 1; i < vals.length; i++) {
            long val = vals[i], lo = low[i], hi = high[i];
            bad |= (val - lo - 1) | (hi - val - 1); // negative: not allowed
            low[left[i]] = lo;
            high[left[i]] = val;
            low[right[i]] = val;
            high[right[i]] = hi;
        }
        return bad >= 0;
    }
}
