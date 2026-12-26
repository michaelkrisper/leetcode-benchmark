// @algo Counts the three values without branches and refills the array instead of swapping elements
void sortColors(int* nums, int numsSize) {
    int ones = 0, twos = 0;
    for (int i = 0; i < numsSize; i++) {
        ones += nums[i] & 1;
        twos += nums[i] >> 1;
    }
    int zeros = numsSize - ones - twos;
    for (int i = 0; i < numsSize; i++) nums[i] = (i >= zeros) + (i >= zeros + ones);
}
