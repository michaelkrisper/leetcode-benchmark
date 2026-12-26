struct ListNode* reverseKGroup(struct ListNode* head, int k) {
    int len = 0;
    for (struct ListNode* cur = head; cur; cur = cur->next) len++;
    struct ListNode dummy = {0, head};
    struct ListNode* prev = &dummy;
    for (; len >= k; len -= k) {
        struct ListNode* tail = prev->next;
        struct ListNode* cur = tail;
        struct ListNode* group = NULL;
        for (int i = 0; i < k; i++) {
            struct ListNode* next = cur->next;
            cur->next = group;
            group = cur;
            cur = next;
        }
        prev->next = group;
        tail->next = cur;
        prev = tail;
    }
    return dummy.next;
}
