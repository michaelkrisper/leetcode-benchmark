class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                # head and meeting point are equally far from the start of the cycle
                node = head
                while node is not slow:
                    node = node.next
                    slow = slow.next
                return node
        return None
