int findKthLargest(int* nums, int numsSize, int k) {
    int counts[20001] = {0};  // values from -10000 to 10000
    for (int i = 0; i < numsSize; i++) counts[nums[i] + 10000]++;
    int v = 20000;
    while (counts[v] < k) k -= counts[v--];
    return v - 10000;
}
