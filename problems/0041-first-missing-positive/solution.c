int firstMissingPositive(int* nums, int numsSize) {
    // put every value 1..n at index value - 1
    for (int i = 0; i < numsSize; i++) {
        while (nums[i] > 0 && nums[i] <= numsSize && nums[nums[i] - 1] != nums[i]) {
            int j = nums[i] - 1;
            int t = nums[j];
            nums[j] = nums[i];
            nums[i] = t;
        }
    }
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] != i + 1) return i + 1;
    }
    return numsSize + 1;
}
