func getIntersectionNode(headA, headB *ListNode) *ListNode {
	// after switching lists both pointers have the same distance to the end
	a, b := headA, headB
	for a != b {
		if a != nil {
			a = a.Next
		} else {
			a = headB
		}
		if b != nil {
			b = b.Next
		} else {
			b = headA
		}
	}
	return a
}
