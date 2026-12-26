// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
int longestConsecutive(int* nums, int numsSize) {
    if (numsSize == 0) return 0;
    int n = numsSize, count[3][2048] = {0};
    unsigned* from = malloc(2 * n * sizeof(unsigned));
    unsigned* to = from + n;
    void* memory = from;
    for (int i = 0; i < n; i++) {
        unsigned x = from[i] = nums[i] ^ 0x80000000;  // negative numbers first
        count[0][x & 2047]++;
        count[1][x >> 11 & 2047]++;
        count[2][x >> 22]++;
    }
    for (int d = 0; d < 3; d++) {
        for (int v = 0, sum = 0; v < 2048; v++) {
            int c = count[d][v];
            count[d][v] = sum;
            sum += c;
        }
        for (int i = 0; i < n; i++) to[count[d][from[i] >> 11 * d & 2047]++] = from[i];
        unsigned* t = from;
        from = to;
        to = t;
    }
    int run = 1, best = 1;
    for (int i = 1; i < n; i++) {
        unsigned diff = from[i] - from[i - 1];
        run = diff > 1 ? 1 : run + diff;
        best = run > best ? run : best;
    }
    free(memory);
    return best;
}
