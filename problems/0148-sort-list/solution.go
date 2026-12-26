func sortList(head *ListNode) *ListNode {
	// bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
	var runs [32]*ListNode
	for head != nil {
		run := head
		head = head.Next
		run.Next = nil
		i := 0
		for ; runs[i] != nil; i++ {
			run = merge(runs[i], run)
			runs[i] = nil
		}
		runs[i] = run
	}
	var res *ListNode
	for _, run := range runs {
		res = merge(run, res)
	}
	return res
}

func merge(a, b *ListNode) *ListNode {
	dummy := &ListNode{}
	tail := dummy
	for a != nil && b != nil {
		if a.Val <= b.Val {
			tail.Next = a
			a = a.Next
		} else {
			tail.Next = b
			b = b.Next
		}
		tail = tail.Next
	}
	if a != nil {
		tail.Next = a
	} else {
		tail.Next = b
	}
	return dummy.Next
}
