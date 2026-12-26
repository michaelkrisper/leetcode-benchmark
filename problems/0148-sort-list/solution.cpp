class Solution {
    ListNode* merge(ListNode* a, ListNode* b) {
        ListNode dummy;
        ListNode* tail = &dummy;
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

public:
    ListNode* sortList(ListNode* head) {
        // bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
        array<ListNode*, 32> runs{};
        while (head) {
            ListNode* run = head;
            head = head->next;
            run->next = nullptr;
            int i = 0;
            for (; runs[i]; ++i) {
                run = merge(runs[i], run);
                runs[i] = nullptr;
            }
            runs[i] = run;
        }
        ListNode* res = nullptr;
        for (ListNode* run : runs) res = merge(run, res);
        return res;
    }
};
