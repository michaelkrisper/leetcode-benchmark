public class Solution
{
    public ListNode GetIntersectionNode(ListNode headA, ListNode headB)
    {
        // after switching lists both pointers have the same distance to the end
        ListNode a = headA, b = headB;
        while (a != b)
        {
            a = a == null ? headB : a.next;
            b = b == null ? headA : b.next;
        }
        return a;
    }
}
