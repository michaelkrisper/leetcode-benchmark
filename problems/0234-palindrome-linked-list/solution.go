func isPalindrome(head *ListNode) bool {
	slow, fast := head, head
	for fast != nil && fast.Next != nil {
		slow = slow.Next
		fast = fast.Next.Next
	}
	// reverse the second half
	var tail *ListNode
	for slow != nil {
		next := slow.Next
		slow.Next = tail
		tail = slow
		slow = next
	}
	for ; tail != nil; tail, head = tail.Next, head.Next {
		if head.Val != tail.Val {
			return false
		}
	}
	return true
}
