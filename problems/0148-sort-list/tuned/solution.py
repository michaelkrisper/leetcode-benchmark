# @algo Copies the values to a list, sorts it with list.sort and writes them back to the nodes instead of relinking pointers
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals = []
        node = head
        while node:
            vals.append(node.val)
            node = node.next
        vals.sort()
        node = head
        for node_val in vals:
            node.val = node_val
            node = node.next
        return head
