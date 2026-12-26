// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers
class Solution {
    private static final int LIMIT = 100000;
    private static final int[] VALS = new int[50000], SORTED = new int[50000]; // kept between calls

    public ListNode sortList(ListNode head) {
        int[] vals = VALS;
        int n = 0;
        for (var node = head; node != null; node = node.next) vals[n++] = node.val + LIMIT; // below 2^18
        sortBy(vals, SORTED, n, 0);
        sortBy(SORTED, vals, n, 9);
        n = 0;
        for (var node = head; node != null; node = node.next) node.val = vals[n++] - LIMIT;
        return head;
    }

    private static void sortBy(int[] from, int[] to, int n, int shift) {
        int[] at = new int[513];
        for (int i = 0; i < n; i++) at[(from[i] >>> shift & 511) + 1]++;
        for (int v = 1; v < 512; v++) at[v] += at[v - 1];
        for (int i = 0; i < n; i++) to[at[from[i] >>> shift & 511]++] = from[i];
    }
}
