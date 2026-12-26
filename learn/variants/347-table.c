/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* topKFrequent(int* nums, int numsSize, int k, int* returnSize) {
    int counts[20001] = {0}, next[20001];  // values from -10000 to 10000; next: value with the same count, -1 = none
    for (int i = 0; i < numsSize; i++) counts[nums[i] + 10000]++;
    int* buckets = malloc((numsSize + 1) * sizeof(int));  // first value of every frequency
    for (int i = 0; i <= numsSize; i++) buckets[i] = -1;
    for (int v = 0; v <= 20000; v++) {
        if (counts[v]) {
            next[v] = buckets[counts[v]];
            buckets[counts[v]] = v;
        }
    }
    int* res = malloc(k * sizeof(int));
    int n = 0;
    for (int count = numsSize; n < k; count--) {
        for (int v = buckets[count]; v >= 0 && n < k; v = next[v]) res[n++] = v - 10000;
    }
    free(buckets);
    *returnSize = n;
    return res;
}
