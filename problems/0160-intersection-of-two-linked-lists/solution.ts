function getIntersectionNode(headA: ListNode | null, headB: ListNode | null): ListNode | null {
    // after switching lists both pointers have the same distance to the end
    let a = headA, b = headB;
    while (a !== b) {
        a = a ? a.next : headB;
        b = b ? b.next : headA;
    }
    return a;
}
