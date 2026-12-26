class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        var dummy = new ListNode(0, head);
        ListNode fast = head, slow = dummy;
        while (n-- > 0) fast = fast.next;
        while (fast != null) {
            fast = fast.next;
            slow = slow.next;
        }
        slow.next = slow.next.next;
        return dummy.next;
    }
}
