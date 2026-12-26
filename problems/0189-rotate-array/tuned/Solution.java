// @algo One block copy (memmove) with a buffer for the smaller part instead of reversing three times
class Solution {
    private static final int[] SAVED = new int[50000];

    public void rotate(int[] nums, int k) {
        k %= nums.length;
        int front = nums.length - k;
        if (k <= front) {
            System.arraycopy(nums, front, SAVED, 0, k);
            System.arraycopy(nums, 0, nums, k, front);
            System.arraycopy(SAVED, 0, nums, 0, k);
        } else {
            System.arraycopy(nums, 0, SAVED, 0, front);
            System.arraycopy(nums, front, nums, 0, k);
            System.arraycopy(SAVED, 0, nums, k, front);
        }
    }
}
