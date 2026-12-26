struct ListNode* getIntersectionNode(struct ListNode* headA, struct ListNode* headB) {
    // after switching lists both pointers have the same distance to the end
    struct ListNode *a = headA, *b = headB;
    while (a != b) {
        a = a ? a->next : headB;
        b = b ? b->next : headA;
    }
    return a;
}
