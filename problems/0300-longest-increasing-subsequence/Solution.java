class Solution {
    public int lengthOfLIS(int[] nums) {
        var tails = new int[nums.length]; // tails[i] = smallest end of an increasing subsequence of length i + 1
        int size = 0;
        for (int x : nums) {
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (tails[mid] < x) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = x;
            if (lo == size) size++;
        }
        return size;
    }
}
