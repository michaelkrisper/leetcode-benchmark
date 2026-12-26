// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @out Solution.Rows = $.toLists()
class Solution {
    /** Eight byte each, the first len count. */
    record Rows(long[] rows, int len) {
        List<List<Integer>> toLists() {
            var out = new ArrayList<List<Integer>>();
            for (long row : rows) {
                var list = new ArrayList<Integer>();
                for (int k = 0; k < len; k++) list.add((int) (byte) (row >> 8 * k));
                out.add(list);
            }
            return out;
        }
    }

    public Rows permute(int[] nums) {
        int total = 1, size = 1;
        for (int k = 2; k <= nums.length; k++) total *= k;
        long[] rows = new long[total];
        for (int k = 0; k < nums.length; k++) {
            for (int at = k; at >= 0; at--) insert(rows, size, nums[k], at);
            size *= k + 1;
        }
        return new Rows(rows, nums.length);
    }

    private static void insert(long[] rows, int size, int num, int at) {
        long before = (1L << 8 * at) - 1, after = ~before, x = (num & 255L) << 8 * at;
        int to = at * size;
        for (int i = 0; i < size; i++) rows[to + i] = (rows[i] & before) | (rows[i] & after) << 8 | x;
    }
}
