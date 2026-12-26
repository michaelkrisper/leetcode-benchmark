func copyRandomList(head *Node) *Node {
	if head == nil {
		return nil
	}
	// put every copy right behind its original
	for node := head; node != nil; node = node.Next.Next {
		node.Next = &Node{Val: node.Val, Next: node.Next}
	}
	for node := head; node != nil; node = node.Next.Next {
		if node.Random != nil {
			node.Next.Random = node.Random.Next
		}
	}
	// separate the two lists
	res := head.Next
	for node := head; node != nil; node = node.Next {
		dup := node.Next
		node.Next = dup.Next
		if dup.Next != nil {
			dup.Next = dup.Next.Next
		}
	}
	return res
}
