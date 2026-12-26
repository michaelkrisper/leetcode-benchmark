// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists Lists = toLists($)
// @out Ints = lc_list($)
enum { LIM = 10000 };

typedef struct {
    int* vals;  // all lists one after the other
    int* ends;  // end of each list, same memory block
    int size;
} Lists;

static Lists toLists(struct ListNode** lists, int n) {
    int total = 0;
    for (int i = 0; i < n; i++) {
        for (struct ListNode* p = lists[i]; p; p = p->next) total++;
    }
    Lists l = {malloc((total + n + 1) * sizeof(int)), NULL, n};
    l.ends = l.vals + total;
    total = 0;
    for (int i = 0; i < n; i++) {
        for (struct ListNode* p = lists[i]; p; p = p->next) l.vals[total++] = p->val;
        l.ends[i] = total;
    }
    return l;
}

Ints mergeKLists(Lists lists) {
    static unsigned short counts[2 * LIM + 1];
    int n = lists.size ? lists.ends[lists.size - 1] : 0;
    for (int i = 0; i < n; i++) counts[lists.vals[i] + LIM]++;
    Ints res = {malloc((n + 2) * sizeof(int)), n};
    int* to = res.at;
    for (int v = -LIM; v <= LIM; v++) {
        int count = counts[v + LIM];
        to[0] = to[1] = v;  // most values occur at most twice: no unpredictable loop
        for (int k = 2; k < count; k++) to[k] = v;
        to += count;
    }
    memset(counts, 0, sizeof counts);
    return res;
}
