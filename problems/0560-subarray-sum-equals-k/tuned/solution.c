// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
int subarraySum(int* nums, int numsSize, int k) {
    static uint16_t* table;  // kept between calls
    static int capacity;
    int lo = 0, hi = 0, sum = 0, res = 0;
    for (int i = 0; i < numsSize; i++) {
        sum += nums[i];
        lo = sum < lo ? sum : lo;
        hi = sum > hi ? sum : hi;
    }
    if (abs(k) > hi - lo) return 0;
    int size = hi - lo + abs(k) + 1;
    if (size > capacity) {
        free(table);
        table = malloc(size * sizeof *table);
        capacity = size;
    }
    memset(table, 0, size * sizeof *table);
    uint16_t* starts = table - lo + (k < 0 ? -k : 0);  // starts[s + k]: earlier prefix sums equal to s
    starts[k] = 1;
    sum = 0;
    for (int i = 0; i < numsSize; i++) {
        sum += nums[i];
        res += starts[sum];
        starts[sum + k]++;
    }
    return res;
}
