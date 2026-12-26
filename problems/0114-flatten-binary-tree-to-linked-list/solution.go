func flatten(root *TreeNode) {
	for cur := root; cur != nil; cur = cur.Right {
		if cur.Left == nil {
			continue
		}
		// the right subtree follows the last pre-order node of the left subtree
		last := cur.Left
		for last.Right != nil {
			last = last.Right
		}
		last.Right = cur.Right
		cur.Right = cur.Left
		cur.Left = nil
	}
}
