// @algo Linear count instead of a binary search: how many ends are smaller than x? The JIT turns it into SIMD, and there is no unpredictable jump
class Solution {
    public int lengthOfLIS(int[] nums) {
        int[] tails = new int[nums.length]; // tails[k]: smallest end of an increasing subsequence of length k + 1
        int size = 0;
        for (int x : nums) {
            int at = smaller(tails, size, x);
            tails[at] = x;
            if (at == size) size++;
        }
        return size;
    }

    private static int smaller(int[] tails, int size, int x) {
        int n = 0;
        for (int k = 0; k < size; k++) n += tails[k] - x >>> 31;
        return n;
    }
}
