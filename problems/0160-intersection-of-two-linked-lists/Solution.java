class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        // after switching lists both pointers have the same distance to the end
        ListNode a = headA, b = headB;
        while (a != b) {
            a = a == null ? headB : a.next;
            b = b == null ? headA : b.next;
        }
        return a;
    }
}
