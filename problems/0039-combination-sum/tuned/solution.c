// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @out Combos = toLists($)
typedef struct {
    int8_t size, vals[23];
} Combo;

typedef struct {
    Combo* at;
    int size;
} Combos;

static uint64_t reach[41];  // reach[c]: bit s = s is a sum of candidates >= c

static void extend(Combos* res, Combo* path, uint64_t candidates, int left) {
    for (; candidates; candidates &= candidates - 1) {
        int c = __builtin_ctzll(candidates);
        if (!(reach[c] >> left & 1)) return;
        if (!(reach[c] >> (left - c) & 1)) continue;
        path->vals[path->size++] = c;
        if (left == c) res->at[res->size++] = *path;
        else extend(res, path, candidates, left - c);
        path->size--;
    }
}

Combos combinationSum(int* candidates, int candidatesSize, int target) {
    uint64_t set = 0, sums = 1;
    for (int i = 0; i < candidatesSize; i++) set |= 1ull << candidates[i];
    set &= (2ull << target) - 1;
    for (int c = target; c > 1; c--) {
        if (!(set >> c & 1)) continue;
        for (int s = c; s <= target; s *= 2) sums |= sums << s;
        reach[c] = sums;
    }
    Combos res = {malloc(150 * sizeof(Combo)), 0};
    Combo path = {0};
    extend(&res, &path, set, target);
    return res;
}

static int** toLists(Combos s, int* size, int** cols) {
    int** lists = malloc((s.size + 1) * sizeof(int*));
    *cols = malloc((s.size + 1) * sizeof(int));
    for (int i = 0; i < s.size; i++) {
        int n = (*cols)[i] = s.at[i].size;
        lists[i] = malloc(n * sizeof(int));
        for (int k = 0; k < n; k++) lists[i][k] = s.at[i].vals[k];
    }
    *size = s.size;
    return lists;
}
