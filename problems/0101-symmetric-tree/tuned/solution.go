// @algo Tree as an array with indices instead of pointers (parents before children): one pass through the left half, every node knows its mirror node and hands it on to the children
// @in root []lcNode = lcFlat($)

func isSymmetric(tree []lcNode) bool {
	var mirror [1024]uint16 // opposite node; 0 = no node
	root, end := tree[1], len(tree)
	if root.right > 0 {
		end = int(root.right) // the left half are the nodes 2..end-1
	}
	ok := (root.left == 0) == (root.right == 0)
	mirror[root.left&1023] = root.right
	for i := 2; i < end; i++ {
		a, b := tree[i], tree[mirror[i&1023]]
		if a.val != b.val || (a.left == 0) != (b.right == 0) || (a.right == 0) != (b.left == 0) {
			ok = false
		}
		mirror[a.left&1023] = b.right
		mirror[a.right&1023] = b.left
	}
	return ok
}
