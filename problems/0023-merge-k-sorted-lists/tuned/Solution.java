// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists Solution.Lists = Solution.Lists.of($)
// @out int[] = Lc.list($)
class Solution {
    /** All lists one after the other and the end of each list. */
    record Lists(int[] vals, int[] ends) {
        static Lists of(ListNode[] lists) {
            int[] vals = {}, ends = new int[lists.length];
            for (int i = 0; i < lists.length; i++) {
                int[] list = Lc.values(lists[i]);
                int from = vals.length;
                if (vals.length + list.length > 0) vals = Arrays.copyOf(vals, from + list.length);
                System.arraycopy(list, 0, vals, from, list.length);
                ends[i] = vals.length;
            }
            return new Lists(vals, ends);
        }
    }

    private static final int LIM = 10000;

    public int[] mergeKLists(Lists lists) {
        int[] vals = lists.vals, counts = new int[2 * LIM + 1], res = new int[vals.length + 2];
        for (int v : vals) counts[v + LIM]++;
        int at = 0;
        for (int i = 0; i < counts.length; i++) {
            int count = counts[i], v = i - LIM;
            res[at] = v; // most values occur at most twice: no unpredictable loop
            res[at + 1] = v;
            for (int k = 2; k < count; k++) res[at + k] = v;
            at += count;
        }
        return Arrays.copyOf(res, at);
    }
}
