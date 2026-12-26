// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
enum { LIMIT = 10000, VALUES = 2 * LIMIT + 1, STEP = 512 };

int* topKFrequent(int* nums, int numsSize, int k, int* returnSize) {
    int freq[VALUES] = {0}, classes[100000 / STEP + 1] = {0}, exact[STEP] = {0};
    for (int i = 0; i < numsSize; i++) freq[nums[i] + LIMIT]++;
    // k-th largest frequency: first its class, then the exact value
    for (int v = 0; v < VALUES; v++) classes[(unsigned)freq[v] / STEP]++;
    int c = 100000 / STEP, f = STEP - 1, rest = k;
    while (classes[c] < rest) rest -= classes[c--];
    for (int v = 0; v < VALUES; v++) {
        unsigned offset = freq[v] - c * STEP;
        if (offset < STEP) exact[offset]++;
    }
    while (exact[f] < rest) rest -= exact[f--];
    int least = c * STEP + f, n = 0;
    int* res = malloc((k + 1) * sizeof(int));
    for (int v = 0; v < VALUES; v++) {
        res[n] = v - LIMIT;
        n += freq[v] >= least;
    }
    *returnSize = k;
    return res;
}
