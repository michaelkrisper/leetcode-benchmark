// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers
struct ListNode* sortList(struct ListNode* head) {
    enum { MAXN = 50000, LIMIT = 100000, DIGIT = 512 };
    static int vals[MAXN], sorted[MAXN];
    int n = 0, low[DIGIT] = {0}, high[DIGIT] = {0};
    for (struct ListNode* node = head; node; node = node->next) {
        int x = vals[n++] = node->val + LIMIT;  // below 2^18
        low[(unsigned)x % DIGIT]++;
        high[(unsigned)x / DIGIT]++;
    }
    for (int v = 0, a = 0, b = 0; v < DIGIT; v++) {
        a += low[v];
        b += high[v];
        low[v] = a - low[v];
        high[v] = b - high[v];
    }
    for (int i = 0; i < n; i++) sorted[low[(unsigned)vals[i] % DIGIT]++] = vals[i];
    for (int i = 0; i < n; i++) vals[high[(unsigned)sorted[i] / DIGIT]++] = sorted[i];
    int i = 0;
    for (struct ListNode* node = head; node; node = node->next) node->val = vals[i++] - LIMIT;
    return head;
}
