class Solution {
    public ListNode sortList(ListNode head) {
        // bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
        var runs = new ListNode[32];
        while (head != null) {
            var run = head;
            head = head.next;
            run.next = null;
            int i = 0;
            for (; runs[i] != null; i++) {
                run = merge(runs[i], run);
                runs[i] = null;
            }
            runs[i] = run;
        }
        ListNode res = null;
        for (var run : runs) res = merge(run, res);
        return res;
    }

    private static ListNode merge(ListNode a, ListNode b) {
        var dummy = new ListNode();
        var tail = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) {
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;
        return dummy.next;
    }
}
