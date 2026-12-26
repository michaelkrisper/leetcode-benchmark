int maxProduct(int* nums, int numsSize) {
    int best = nums[0];
    int hi = 1, lo = 1;  // largest and smallest product of a subarray ending here
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        if (x < 0) {
            int t = hi;
            hi = lo;
            lo = t;
        }
        hi = hi * x > x ? hi * x : x;
        lo = lo * x < x ? lo * x : x;
        if (hi > best) best = hi;
    }
    return best;
}
