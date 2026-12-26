class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            length += 1
            cur = cur.next
        dummy = prev = ListNode(0, head)
        for _ in range(length // k):
            tail = cur = prev.next
            group = None
            for _ in range(k):
                following = cur.next
                cur.next = group
                group = cur
                cur = following
            prev.next = group
            tail.next = cur
            prev = tail
        return dummy.next
