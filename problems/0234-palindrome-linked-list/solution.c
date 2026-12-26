bool isPalindrome(struct ListNode* head) {
    struct ListNode* slow = head;
    struct ListNode* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    // reverse the second half
    struct ListNode* tail = NULL;
    while (slow) {
        struct ListNode* next = slow->next;
        slow->next = tail;
        tail = slow;
        slow = next;
    }
    for (; tail; tail = tail->next, head = head->next) {
        if (head->val != tail->val) return false;
    }
    return true;
}
