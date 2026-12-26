static struct ListNode* merge(struct ListNode* a, struct ListNode* b) {
    struct ListNode dummy = {0, NULL};
    struct ListNode* tail = &dummy;
    while (a && b) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }
        tail = tail->next;
    }
    tail->next = a ? a : b;
    return dummy.next;
}

struct ListNode* sortList(struct ListNode* head) {
    // bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
    struct ListNode* runs[32] = {NULL};
    while (head) {
        struct ListNode* run = head;
        head = head->next;
        run->next = NULL;
        int i = 0;
        for (; runs[i]; i++) {
            run = merge(runs[i], run);
            runs[i] = NULL;
        }
        runs[i] = run;
    }
    struct ListNode* res = NULL;
    for (int i = 0; i < 32; i++) res = merge(runs[i], res);
    return res;
}
