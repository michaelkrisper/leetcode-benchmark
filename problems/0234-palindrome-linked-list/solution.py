class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # reverse the second half
        tail = None
        while slow:
            following = slow.next
            slow.next = tail
            tail = slow
            slow = following
        while tail:
            if head.val != tail.val:
                return False
            head = head.next
            tail = tail.next
        return True
