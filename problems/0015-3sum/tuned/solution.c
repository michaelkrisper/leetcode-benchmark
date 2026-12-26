// @algo Values as a bit set: for each a the mirrored set is shifted and combined with the original, so one step checks 64 (256 with SIMD) values of b at once; triplets one after the other in one array
// @out Triplets = toLists($)
enum { LIM = 100000, WORDS = 2 * LIM / 64 + 2, BLOCK = 8 };

typedef struct {
    int (*at)[3];
    int size;
} Triplets;

static void add(Triplets* t, int a, int b, int c) {
    int* to = t->at[t->size++];
    to[0] = a;
    to[1] = b;
    to[2] = c;
}

Triplets threeSum(int* nums, int numsSize) {
    static unsigned char counts[2 * LIM + 1];              // of each value, at most 3
    static uint64_t has[WORDS + BLOCK], mirror[WORDS + BLOCK + 2];  // bit v + LIM and bit LIM - v + 64: value v exists
    unsigned char* count = counts + LIM;
    for (int i = 0; i < numsSize; i++) {
        int v = nums[i], x = v + LIM, y = LIM - v + 64;
        if (count[v] < 3) count[v]++;
        has[x / 64] |= 1ull << x % 64;
        mirror[y / 64] |= 1ull << y % 64;
    }
    Triplets res = {malloc(((size_t)numsSize * numsSize / 6 + numsSize) * sizeof *res.at), 0};
    if (count[0] == 3) add(&res, 0, 0, 0);
    for (int w = 0; w <= LIM / 64; w++) {
        for (uint64_t m = has[w]; m; m &= m - 1) {
            int a = w * 64 + __builtin_ctzll(m) - LIM;
            if (a >= 0) break;
            if (count[a] > 1 && -2 * a <= LIM && count[-2 * a]) add(&res, a, a, -2 * a);
            if (a % 2 == 0 && count[-a / 2] > 1) add(&res, a, -a / 2, -a / 2);
            // a < b < c: b exists if bit x = b + LIM is set, c = -a - b if bit x + a + 64 of the mirror is set
            int low = (2 * a + 1 > -LIM ? a + 1 : -LIM - a) + LIM, high = (-a - 1) / 2 + LIM;
            for (int i = low / 64; i <= high / 64; i += BLOCK) {
                int from = i * 64 + a + 64, shift = from % 64;
                const uint64_t *b = has + i, *c = mirror + from / 64;
                uint64_t hits[BLOCK], any = 0;
                for (int k = 0; k < BLOCK; k++) {
                    hits[k] = b[k] & (c[k] >> shift | c[k + 1] << 1 << (63 - shift));
                    any |= hits[k];
                }
                if (!any) continue;
                for (int k = 0; k < BLOCK; k++) {
                    for (uint64_t h = hits[k]; h; h &= h - 1) {
                        int x = (i + k) * 64 + __builtin_ctzll(h);
                        if (low <= x && x <= high) add(&res, a, x - LIM, LIM - a - x);
                    }
                }
            }
        }
    }
    for (int i = 0; i < numsSize; i++) {
        int v = nums[i];
        count[v] = 0;
        has[(v + LIM) / 64] = 0;
        mirror[(LIM - v + 64) / 64] = 0;
    }
    return res;
}

static int** toLists(Triplets t, int* size, int** cols) {
    int** out = malloc((t.size + 1) * sizeof(int*));
    *cols = malloc((t.size + 1) * sizeof(int));
    for (int i = 0; i < t.size; i++) {
        out[i] = memcpy(malloc(3 * sizeof(int)), t.at[i], 3 * sizeof(int));
        (*cols)[i] = 3;
    }
    *size = t.size;
    return out;
}
