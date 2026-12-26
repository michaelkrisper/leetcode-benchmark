void moveZeroes(int* nums, int numsSize) {
    int pos = 0;  // where the next non-zero element goes
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] != 0) {
            int x = nums[i];
            nums[i] = nums[pos];
            nums[pos++] = x;
        }
    }
}
