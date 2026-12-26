// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
class Solution {
    public int findDuplicate(int[] nums) {
        long[] seen = new long[nums.length / 64 + 1];
        for (int x : nums) {
            long word = seen[x >> 6], bit = 1L << x;
            if ((word & bit) != 0) return x;
            seen[x >> 6] = word | bit;
        }
        return 0;
    }
}
