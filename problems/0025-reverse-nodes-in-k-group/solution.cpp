class Solution {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        int len = 0;
        for (ListNode* cur = head; cur; cur = cur->next) ++len;
        ListNode dummy(0, head);
        ListNode* prev = &dummy;
        for (; len >= k; len -= k) {
            ListNode* tail = prev->next;
            ListNode* cur = tail;
            ListNode* group = nullptr;
            for (int i = 0; i < k; ++i) {
                ListNode* next = cur->next;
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
};
