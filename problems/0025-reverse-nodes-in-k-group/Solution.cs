public class Solution
{
    public ListNode ReverseKGroup(ListNode head, int k)
    {
        int len = 0;
        for (var cur = head; cur != null; cur = cur.next) len++;
        var dummy = new ListNode(0, head);
        var prev = dummy;
        for (; len >= k; len -= k)
        {
            ListNode tail = prev.next, cur = tail, group = null;
            for (int i = 0; i < k; i++)
            {
                var next = cur.next;
                cur.next = group;
                group = cur;
                cur = next;
            }
            prev.next = group;
            tail.next = cur;
            prev = tail;
        }
        return dummy.next;
    }
}
