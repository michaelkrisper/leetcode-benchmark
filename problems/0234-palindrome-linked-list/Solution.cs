public class Solution
{
    public bool IsPalindrome(ListNode head)
    {
        ListNode slow = head, fast = head;
        while (fast?.next != null)
        {
            slow = slow.next;
            fast = fast.next.next;
        }
        // reverse the second half
        ListNode tail = null;
        while (slow != null)
        {
            var next = slow.next;
            slow.next = tail;
            tail = slow;
            slow = next;
        }
        for (; tail != null; tail = tail.next, head = head.next)
        {
            if (head.val != tail.val) return false;
        }
        return true;
    }
}
