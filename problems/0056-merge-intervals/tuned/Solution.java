// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals int[] = Solution.toPairs($)
// @out int[] = Solution.toRows($)
class Solution {
    private static final short[] REACH = new short[10001];
    private static final int[] RES = new int[20002];

    /** Start and end alternate in both arrays. */
    public int[] merge(int[] intervals) {
        short[] reach = REACH; // furthest end of the intervals with this start, -1 = none
        int[] res = RES;
        Arrays.fill(reach, (short) -1);
        for (int i = 0; i + 1 < intervals.length; i += 2) {
            int start = intervals[i];
            reach[start] = (short) Math.max(reach[start], intervals[i + 1]);
        }
        int size = 0;
        for (int start = 0, last = -1; start < reach.length; start++) {
            int end = reach[start];
            if (end <= last) continue; // none or covered
            if (start > last) {
                res[size] = start;
                size += 2;
            }
            res[size - 1] = last = end;
        }
        return Arrays.copyOf(res, size);
    }

    static int[] toPairs(int[][] rows) {
        int[] out = new int[2 * rows.length];
        for (int i = 0; i < out.length; i++) out[i] = rows[i / 2][i % 2];
        return out;
    }

    static int[][] toRows(int[] pairs) {
        int[][] out = new int[pairs.length / 2][2];
        for (int i = 0; i < pairs.length; i++) out[i / 2][i % 2] = pairs[i];
        return out;
    }
}
