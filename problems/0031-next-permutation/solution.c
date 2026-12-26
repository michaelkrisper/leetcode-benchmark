static void swap(int* a, int* b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void nextPermutation(int* nums, int numsSize) {
    int i = numsSize - 1;
    while (i > 0 && nums[i - 1] >= nums[i]) i--;
    if (i > 0) {
        int j = numsSize - 1;
        while (nums[j] <= nums[i - 1]) j--;
        swap(&nums[i - 1], &nums[j]);
    }
    for (int lo = i, hi = numsSize - 1; lo < hi; lo++, hi--) swap(&nums[lo], &nums[hi]);
}
