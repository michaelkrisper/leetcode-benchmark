public class Solution
{
    public ListNode SortList(ListNode head)
    {
        // bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
        var runs = new ListNode[32];
        while (head != null)
        {
            var run = head;
            head = head.next;
            run.next = null;
            int i = 0;
            for (; runs[i] != null; i++)
            {
                run = Merge(runs[i], run);
                runs[i] = null;
            }
            runs[i] = run;
        }
        ListNode res = null;
        foreach (var run in runs) res = Merge(run, res);
        return res;
    }

    private static ListNode Merge(ListNode a, ListNode b)
    {
        var dummy = new ListNode(0);
        var tail = dummy;
        while (a != null && b != null)
        {
            if (a.val <= b.val)
            {
                tail.next = a;
                a = a.next;
            }
            else
            {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a ?? b;
        return dummy.next;
    }
}
