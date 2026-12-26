// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals Pairs = toPairs($)
// @out Pairs = toRows($)
typedef struct {
    int (*at)[2];
    int size;
} Pairs;

static Pairs toPairs(int** rows, int n, int* cols) {
    Pairs p = {malloc(n * sizeof *p.at), n};
    for (int i = 0; i < n; i++) memcpy(p.at[i], rows[i], sizeof *p.at);
    return p;
}

static int** toRows(Pairs p, int* size, int** cols) {
    int** rows = malloc(p.size * sizeof(int*));
    *cols = malloc(p.size * sizeof(int));
    for (int i = 0; i < p.size; i++) {
        rows[i] = memcpy(malloc(sizeof *p.at), p.at[i], sizeof *p.at);
        (*cols)[i] = 2;
    }
    *size = p.size;
    return rows;
}

Pairs merge(Pairs intervals) {
    short reach[10001];  // furthest end of the intervals with this start, -1 = none
    memset(reach, -1, sizeof reach);
    for (int i = 0; i < intervals.size; i++) {
        int start = intervals.at[i][0], end = intervals.at[i][1];
        reach[start] = reach[start] > end ? reach[start] : end;
    }
    Pairs res = {malloc(intervals.size * sizeof *res.at), 0};
    for (int start = 0, end = -1; start <= 10000; start++) {
        if (reach[start] <= end) continue;  // none or covered
        if (start > end) res.at[res.size++][0] = start;
        res.at[res.size - 1][1] = end = reach[start];
    }
    return res;
}
