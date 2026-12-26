static void reverse(int* nums, int lo, int hi) {
    for (; lo < hi; lo++, hi--) {
        int t = nums[lo];
        nums[lo] = nums[hi];
        nums[hi] = t;
    }
}

void rotate(int* nums, int numsSize, int k) {
    k %= numsSize;
    reverse(nums, 0, numsSize - 1);
    reverse(nums, 0, k - 1);
    reverse(nums, k, numsSize - 1);
}
