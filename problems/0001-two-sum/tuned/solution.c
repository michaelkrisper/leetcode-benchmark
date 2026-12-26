// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
enum { BITS = 18, WORDS = 1 << (BITS - 5), MAXN = 10000 };

static inline unsigned slot(int x, unsigned mul) { return (unsigned)x * mul >> (32 - BITS); }

int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    unsigned filter[WORDS] = {0};
    int cand[MAXN], m = 0;
    for (int i = 0; i < numsSize; i++) {
        unsigned h = slot(nums[i], 2654435769u);
        filter[h >> 5] |= 1u << (h & 31);
    }
    for (int i = 0; i < numsSize; i++) {  // branch-free: keep i if the filter may contain its complement
        unsigned h = slot(target - nums[i], 2654435769u);
        cand[m] = i;
        m += filter[h >> 5] >> (h & 31) & 1;
    }

    memset(filter, 0, sizeof filter);
    for (int k = 0; k < m; k++) {
        unsigned h = slot(nums[cand[k]], 3266489917u);
        filter[h >> 5] |= 1u << (h & 31);
    }
    int left = 0;
    for (int k = 0; k < m; k++) {
        unsigned h = slot(target - nums[cand[k]], 3266489917u);
        cand[left] = cand[k];
        left += filter[h >> 5] >> (h & 31) & 1;
    }

    int* res = malloc(2 * sizeof(int));
    *returnSize = 2;
    for (int b = 1; b < left; b++) {
        for (int a = 0; a < b; a++) {
            if (nums[cand[a]] + nums[cand[b]] == target) {
                res[0] = cand[a];
                res[1] = cand[b];
                return res;
            }
        }
    }
    *returnSize = 0;
    return res;
}
