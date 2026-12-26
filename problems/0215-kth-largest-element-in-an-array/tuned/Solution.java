// @algo Counting instead of sorting: one pass into an array of 20001 counters
class Solution {
    private static final int LIMIT = 10000;

    public int findKthLargest(int[] nums, int k) {
        int[] counts = new int[2 * LIMIT + 1];
        for (int x : nums) counts[x + LIMIT]++;
        int v = LIMIT;
        while (counts[v + LIMIT] < k) k -= counts[v-- + LIMIT];
        return v;
    }
}
