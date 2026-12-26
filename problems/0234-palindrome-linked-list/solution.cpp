class Solution {
public:
    bool isPalindrome(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        // reverse the second half
        ListNode* tail = nullptr;
        while (slow) {
            ListNode* next = slow->next;
            slow->next = tail;
            tail = slow;
            slow = next;
        }
        for (; tail; tail = tail->next, head = head->next) {
            if (head->val != tail->val) return false;
        }
        return true;
    }
};
