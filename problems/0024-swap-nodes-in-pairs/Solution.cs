public class Solution
{
    public ListNode SwapPairs(ListNode head)
    {
        var dummy = new ListNode(0, head);
        var prev = dummy;
        while (prev.next?.next != null)
        {
            ListNode a = prev.next, b = a.next;
            a.next = b.next;
            b.next = a;
            prev.next = b;
            prev = a;
        }
        return dummy.next;
    }
}
