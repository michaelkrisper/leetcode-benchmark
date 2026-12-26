class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
        runs = [None] * 32
        while head:
            run = head
            head = head.next
            run.next = None
            i = 0
            while runs[i]:
                run = self.merge(runs[i], run)
                runs[i] = None
                i += 1
            runs[i] = run
        res = None
        for run in runs:
            res = self.merge(run, res)
        return res

    def merge(self, a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
        dummy = tail = ListNode()
        while a and b:
            if a.val <= b.val:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next
        tail.next = a or b
        return dummy.next
