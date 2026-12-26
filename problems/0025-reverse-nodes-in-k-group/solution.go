func reverseKGroup(head *ListNode, k int) *ListNode {
	length := 0
	for cur := head; cur != nil; cur = cur.Next {
		length++
	}
	dummy := &ListNode{Next: head}
	prev := dummy
	for ; length >= k; length -= k {
		tail := prev.Next
		cur := tail
		var group *ListNode
		for i := 0; i < k; i++ {
			next := cur.Next
			cur.Next = group
			group = cur
			cur = next
		}
		prev.Next = group
		tail.Next = cur
		prev = tail
	}
	return dummy.Next
}
